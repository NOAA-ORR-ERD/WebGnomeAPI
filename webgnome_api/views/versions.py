"""
Views for the Appearance objects.
"""
from webgnome_api.common.views import (get_object,
                                       create_object,
                                       update_object,
                                       cors_policy)

from cornice import Service

versions = Service(name='versions', path='/versions',
                     description="versions API", cors_policy=cors_policy)



@versions.get()
def get_appearance(request):
    #returns PyGNOME and API versions in JSON
    import gnome
    import webgnome_api
    import gridded

    return {
        'pygnome_version': gnome.__version__,
        'api_version': webgnome_api.__version__,
        'gridded_version': gridded.__version__,
    }
