# Deployment

This document describes the deployment process for the WebGnome API. The process
is managed through a GitLab CI/CD pipeline that builds, tests, and deploys the
application to different environments.

## Environments

There are two main environments:

- **Development (`dev`)**: This environment is used for testing and development.
  Deployments are triggered by pushes to any branch in the repository. The
  application is accessible at `https://gnome-dev.nos-orr.net`.
- **Production (`prod`)**: This is the live environment for end-users.
  Deployments are triggered by creating and pushing a Git tag. The application
  is accessible at `https://gnome.orr.noaa.gov`.

## CI/CD Pipeline Stages

The deployment pipeline is defined in the `.gitlab-ci.yml` file and consists of
the following stages:

1.  **TestSource**:
    - Builds Python wheel files for the main application (`webgnome-api`) and
      its core dependencies (`pygnome`, `libgoods`).
    - Runs the automated test suite against the source code to ensure code
      quality and correctness.

2.  **BuildImages**:
    - Builds a monolithic Docker image using the multi-stage `dockerfile.mono`.
    - This image is self-contained and includes the Python backend, the frontend
      client, and all necessary configurations and data.
    - The build is tailored for either the `dev` or `prod` environment based on
      the Git ref that triggered the pipeline.
    - The final image is pushed to the GitLab container registry.

3.  **TestImages**:
    - Performs integration tests on the newly built Docker image to verify that
      the application starts and runs correctly within its containerized
      environment.

4.  **Deploy**:
    - This is a **manual** stage that requires user intervention to proceed.
    - It pulls the tested image from the GitLab registry.
    - The image is then tagged and pushed to the Amazon Elastic Container
      Registry (ECR).
    - Finally, it updates the corresponding AWS Fargate service, which triggers
      a new deployment and rolls out the latest version of the application.

## Build Process

The Docker image is created using a multi-stage build defined in
`dockerfile.mono` to create a clean and optimized final image.

1.  **Environment Generation**: The `generate_env.sh` script is run to create a
    self-contained Python environment using `pixi`. It clones the `pygnome`,
    `libgoods`, and `webgnomeapi` repositories, builds them into Python wheels,
    and packages them into a self-extracting installer.
2.  **Frontend Build**: The frontend client is built separately for `dev` and
    `prod` environments, using different configurations
    (`mono-config-client-dev.json` vs. `mono-config-client-prod.json`).
3.  **Final Image Assembly**: A final, minimal Debian-based image is created. It
    installs the Python environment from the self-extracting script, copies over
    the compiled frontend, and adds necessary application files, configuration,
    and startup scripts.

## Deployment Steps

### Development Deployment

1.  **Trigger**: Push a commit to any branch.
2.  **Process**:
    - The pipeline automatically runs the `TestSource`, `BuildImages`, and
      `TestImages` stages.
    - To deploy the changes, a developer must navigate to the GitLab CI/CD
      pipeline view and manually trigger the
      `Push Dev to ECR and Update Fargate Service` job.

### Production Deployment

[Latest Production Deployments](https://gitlab.orr.noaa.gov/gnome/webgnomeapi/-/pipelines?scope=tags)

1.  **Trigger**: Create and push a new Git tag (e.g., `v1.2.3`).
    ```bash
    git tag v1.2.3
    git push origin v1.2.3
    ```
2.  **Process**:
    - The pipeline automatically runs the `TestSource`, `BuildImages`, and
      `TestImages` stages, configured for the `prod` environment.
    - To release the changes to production, a user with appropriate permissions
      must manually trigger the `Push Prod to ECR and Update Fargate Service`
      job in GitLab.

#### Updating Production

When building a new version for production follow these steps:

1. Tag the current state of main for each of the dependency projects (libgoods,
   pygnome, webgnomeclient).
2. Update the references to the projects and their tags to be the versions
   you've just created, in the `.prod: &prod_definition` job, in .gitlab-ci.yml.
   ```
    PYGNOME_VER: v1.1.24
    LIBGOODS_VER: v2.2.4
    WEBGNOME_API_VER: $CI_COMMIT_TAG
    WEBGNOME_CLIENT_VER: v1.1.6
   ```
3. Create a new tag for the webgnomeapi project and push it.
4. Pipeline successful, there should be two manual jobs
   1. `Push Prod to ECR ...` and
   2. `Push Prod to Dev ECR ...`.
   - Running and testing the dev version (2) first is recommended before running
     the prod deployment (1).

### Testing a Production Build in Development

A special job, `Push Prod to Dev ECR and Update Fargate services`, allows a
production-level build (one created from a Git tag) to be deployed to the
development environment. This is useful for final verification of a release
candidate before deploying to the production environment.

## CI/CD Variables

The pipeline relies on several environment variables configured in GitLab CI/CD
settings:

- `FARGATE_SERVICES`: Specifies the target AWS Fargate services to be updated
  during deployment (e.g., `web-api:1 api-worker:2`).
- `FARGATE_CLUSTER`: Defines the name of the AWS Fargate cluster where the
  services are running.
- `ECR_REPO_URI`: The URI of the Amazon Elastic Container Registry repository
  where the Docker images are stored.
- `BUILD_KEY`: A token used during the build process to clone private GitLab
  repositories required for building the environment.
- `OAUTH_TOKEN`: A long-lived refresh token used to authenticate with Gmail for
  sending developer notifications when a user submits feedback via the help
  form.
