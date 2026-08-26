#!/bin/bash

set -e

PYTHON_VER=${PYTHON_VER:-3.13}
PYGNOME_VER=${PYGNOME_VER:-main}
LIBGOODS_VER=${LIBGOODS_VER:-main}
WEBGNOME_API_VER=${WEBGNOME_API_VER:-pixi-tests}

set -x

pixi global install git git-lfs gxx make libxext-devel-cos7-aarch64 libsm-devel-cos7-aarch64 libxrender-cos7-aarch64 libglib wget chrpath bzip2 tar patchelf ca-certificates gcc awk pixi-pack
git lfs install

if [ -d "./.tempenv" ]; then
	rm -rf ./.tempenv
fi

mkdir .tempenv
cd .tempenv

# pixi init && pixi add python"=${PYTHON_VER}"

# pixi add --platform win-64 posix
# # pixi add --platform osx-64 clang  ## !!!!!!!!!!!! Broken when trying to compile pygnome, can't find netcdf even though it's present.
# pixi add --platform linux-64 clang

echo "Cloning repositories..."

if [ -n "${CI_JOB_TOKEN:-}" ]; then
	GIT_USER="gitlab-ci-token"
	GIT_TOKEN="${CI_JOB_TOKEN}"
else
	GIT_USER="build_key"
	GIT_TOKEN="${BUILD_KEY}"
fi

git clone https://${GIT_USER}:${GIT_TOKEN}@gitlab.orr.noaa.gov/gnome/pygnome.git -b $PYGNOME_VER --depth=10
git clone https://${GIT_USER}:${GIT_TOKEN}@gitlab.orr.noaa.gov/gnome/libgoods.git -b $LIBGOODS_VER --depth=10
git clone https://${GIT_USER}:${GIT_TOKEN}@gitlab.orr.noaa.gov/gnome/webgnomeapi.git -b $WEBGNOME_API_VER --depth=10

# awk '!/^#/ && NF' ./pygnome/py_gnome/conda_requirements.txt | while read -r requirement; do pixi add "$requirement"; done
# awk '!/^#/ && NF' ./libgoods/conda_requirements.txt | while read -r requirement; do pixi add "$requirement"; done
# awk '!/^#/ && NF' ./webgnomeapi/conda_requirements.txt | while read -r requirement; do pixi add "$requirement"; done

# pixi add --pypi build pip

rm -rf ./wheelhouse
mkdir ./wheelhouse

#NOTE: these could run in parallel -- is that worth trying to do?

echo "Build the Wheels 🛞"
pushd ./libgoods
git fetch --tags
pixi $READLINE_ARGUMENT
cp dist/libgoods*.whl ../wheelhouse/
popd

pushd pygnome/py_gnome
pixi run -e build313 build_wheel
git fetch --tags
cp dist/gnome*.whl ../../wheelhouse/
popd

pushd webgnomeapi
pixi run build_wheel
git fetch --tags
cp dist/webgnome_api*whl ../wheelhouse
popd

cp webgnomeapi/pixi.toml ./
cp webgnomeapi/pixi.lock ./

echo "Package and inject our build wheels"
# this creates an environment.sh script.
pixi exec pixi-pack -e run \
                    --create-executable \
                    --inject ./wheelhouse/libgoods*.whl \
                    --inject ./wheelhouse/gnome*.whl \
                    --inject ./wheelhouse/webgnome_api*.whl \
                    pixi.toml

# list the created environment
# this doesn't work, 'cause we dont have an environment.tar file
# tar -tf environment.tar | grep -E '\.(conda|tar\.bz2)$' > environment_listing.txt
# this will have to be done in the dockerfile after unpacking the environment.


# pixi exec pixi-pack --manifest-pack pixi.toml \
#                     --create-executable \
#                     --inject $(pwd)/$(find ./wheelhouse/libgoods*.whl) \
# 				    --inject $(pwd)/$(find ./wheelhouse/gnome*.whl) \
# 					--inject $(pwd)/$(find ./wheelhouse/webgnome_api*.whl)
