"""
The base URI + versions service for our server.
"""
import importlib.metadata
from pathlib import Path
import subprocess
import ujson

from gnome.outputters import json
from pyramid.response import Response
from webgnome_api.common.views import (get_object,
                                       create_object,
                                       update_object,
                                       cors_response,
                                       cors_policy)

from cornice import Service

hello = Service(name='hello', path='/', description="Introduction")
versions = Service(name='versions', path='/versions',
                     description="versions JSON API", cors_policy=cors_policy)



@versions.get()
def get_appearance(request):
    #returns PyGNOME and API versions in JSON
    import gnome
    import webgnome_api
    import gridded

    body = {
        'pygnome_version': gnome.__version__,
        'api_version': webgnome_api.__version__,
        'gridded_version': gridded.__version__,
    }
    response = Response(content_type='application/json', body=ujson.dumps(body), charset='utf-8')
    
    return cors_response(request, response)
    
@hello.get()
def get_package_info_response(request):
    """Returns Package Version Information in html."""

    body = ('<html>'
            '    <body>'
            '        <h1>WebGnome API Server Package Versions</h1>'
            f'         <p>{get_pkg_info_table("webgnome_api")}</p>'
            f'         <p>{get_pkg_info_table("gnome")}</p>'
            f'         <p>{get_pkg_info_table("gridded")}</p>'
            f'         <p>{get_pkg_info_table("libgoods")}</p>'
            f'         <p>{get_pkg_info_table("adios_db")}</p>'
            f'         <p>{get_pkg_info_table("pynucos")}</p>'
            f'       <h1>Conda Environment</h1>'
            f'         {get_environment()}\n'
            '    </body>'
            '</html>'
            )

    response = Response(content_type='text/html', body=body)

    return response


def get_pkg_info_table(package):
    """
    Updated to use importlib.metadata
    """
    header_fields = [package]
    try:
        msg_dict = importlib.metadata.metadata(package).json

        rows = []
        # for k in ('Name', 'Version', 'Branch', 'LastUpdate', 'Author'):
        for k in ('name', 'version', 'author'):
            if k in msg_dict:
                rows.append([k + ':', msg_dict[k]])
    except  importlib.metadata.PackageNotFoundError:
        rows = [[f"name: {package}"], ["version: not installed"], ["author: unknown"]]

    return to_table(header_fields, rows)


def to_table(header_items, row_items):
    header = to_table_row(header_items, header=True)
    rows = ''.join([to_table_row(r) for r in row_items])

    return '<table>{}{}</table>'.format(header, rows)


def to_table_row(items, header=False):
    if header is True:
        return f'<tr>{"".join([to_table_header(i) for i in items])}</tr>'
    else:
        return f'<tr>{"".join([to_table_data(i) for i in items])}</tr>'


def to_table_header(item):
    return '<th>{}</th>'.format(item)


def to_table_data(item):
    return '<td>{}</td>'.format(item)


def get_environment():
    '''
    If running in a pixi environment, the results of pix list will be returned.

    Otherwise, if there is a conda environment file in place, it will be read and
    return in a <pre> tag.
    '''
    # set up to read pixi.lock (which is yaml)
    # data  = yaml.load(f, yaml.Loader)
    # data['environments']['run']['packages']['linux-64']

    try:
        result = subprocess.run(["pixi", "list"], capture_output=True, text=True)
        contents = result.stdout
    except Exception: # any exception will let it move on
        # look for conda / pixi environment file
        envpath = Path(__file__).parent / "environment_listing.txt"
        try:
            with open(envpath) as envfile:
                contents = envfile.read()
        except Exception: # I don't like a bare except, but really,
                          # if anything goes wrong, we don't want it to
                          # barf out.
            contents = "Deployed Environment file could not be read"
    html = f"<pre>\n{contents}\n</pre>"

    return html
