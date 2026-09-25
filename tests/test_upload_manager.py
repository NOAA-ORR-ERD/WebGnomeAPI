"""
There really should be some actual tests of the functionily, but for now:
...
"""
import pytest

pytestmark = pytest.mark.skip(reason="importing the upload_manager breaks the test_release.py tests")

# from webgnome_api.views.upload_manager import validate_new_filename

@pytest.mark.parametrize("name, is_ok", [('filename', True),
                                         ('folder1/folder2/filename', True),
                                         # going up the dir tree -- not good!
                                         ('../filename', False),
                                         ('../../folder/filename', False),
                                         # this could be OK, depending on how many levels up it goes
                                         # but for now, we're calling it unsafe
                                         ('folder/../another_name', False),
                                         # absolute path -- not good!
                                         ('/folder1/folder2/filename', False),
                                         ])
def test_validate(name, is_ok):
    assert validate_new_filename(name) is is_ok

