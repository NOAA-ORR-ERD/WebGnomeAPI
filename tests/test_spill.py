"""
Functional tests for the Gnome Spill object Web API
"""
import pprint

pp = pprint.PrettyPrinter(indent=2)

from .base import FunctionalTestBase


class SpillTests(FunctionalTestBase):
    '''
        Tests out the Gnome Spill object API
    '''
    rel_req_data = {'obj_type': 'gnome.spills.release.PointLineRelease',
                    'num_elements': 100,
                    'num_released': 0,
                    'release_time': '2014-04-15T13:22:20.930570',
                    'start_time_invalid': True,
                    'end_release_time': '2014-04-15T13:22:20.930570',
                    'end_position': (28.0, -78.0, 0.0),
                    'start_position': (28.0, -78.0, 0.0),
                    }

    substance_req_data = {'obj_type': 'gnome.spills.substance.NonWeatheringSubstance',
                          'windage_range': (0.01, 0.04),
                          'windage_persist': 900,
                          }

    req_data = {'obj_type': 'gnome.spills.spill.Spill',
                'name': 'What a Name',
                'release': None,
                'substance': None
                }
    fields_to_check = ('id', 'obj_type', 'release', 'substance')

    def create_release_obj(self, req_data):
        resp = self.testapp.post_json('/release', params=req_data)
        return resp.json_body

    def create_substance_obj(self, req_data):
        resp = self.testapp.post_json('/substance', params=req_data)
        return resp.json_body

    def test_get_no_id(self):
        resp = self.testapp.get('/spill')

        assert 'obj_type' in self.req_data
        obj_type = self.req_data['obj_type'].split('.')[-1]

        assert (obj_type, obj_type) in [(name, obj['obj_type'].split('.')[-1])
                                        for name, obj
                                        in resp.json_body.items()]

    def test_get_invalid_id(self):
        obj_id = 0xdeadbeef
        self.testapp.get(f'/spill/{obj_id}', status=404)

    def test_get_valid_id(self):
        # 1. create a Release object
        # 2. create a Substance object
        # 3. create a Spill object
        # 4. get the valid id from the Spill response
        # 5. perform an additional get of the object with a valid id
        # 6. check that our new JSON response matches the one from the create
        rel_obj = self.create_release_obj(self.rel_req_data)

        substance_obj = self.create_substance_obj(self.substance_req_data)

        self.req_data['release'] = rel_obj
        self.req_data['substance'] = substance_obj

        resp1 = self.testapp.post_json('/spill', params=self.req_data)

        obj_id = resp1.json_body['id']
        resp2 = self.testapp.get(f'/spill/{obj_id}')

        for k in self.fields_to_check:
            assert resp2.json_body[k] == resp1.json_body[k]

    def test_post_no_payload(self):
        self.testapp.post_json('/spill', status=400)

    def test_put_no_payload(self):
        self.testapp.put_json('/spill', status=400)

    def test_put_no_id(self):
        rel_obj = self.create_release_obj(self.rel_req_data)
        substance_obj = self.create_substance_obj(self.substance_req_data)

        self.req_data['release'] = rel_obj
        self.req_data['substance'] = substance_obj

        self.testapp.put_json('/spill', params=self.req_data, status=404)

    def test_put_invalid_id(self):
        rel_obj = self.create_release_obj(self.rel_req_data)

        substance_obj = self.create_substance_obj(self.substance_req_data)

        self.req_data['release'] = rel_obj
        self.req_data['substance'] = substance_obj

        params = {}
        params.update(self.req_data)
        params['id'] = str(0xdeadbeef)
        self.testapp.put_json('/spill', params=params, status=404)

    def test_put_valid_id(self):
        rel_obj = self.create_release_obj(self.rel_req_data)

        substance_obj = self.create_substance_obj(self.substance_req_data)

        self.req_data['release'] = rel_obj
        self.req_data['substance'] = substance_obj

        resp = self.testapp.post_json('/spill', params=self.req_data)

        req_data = resp.json_body
        self.perform_updates(req_data)

        resp = self.testapp.put_json('/spill', params=req_data)
        self.check_updates(resp.json_body)

    def test_put_sparse_substance(self):
        rel_obj = self.create_release_obj(self.rel_req_data)

        substance_obj = self.create_substance_obj(self.substance_req_data)

        self.req_data['release'] = rel_obj
        self.req_data['substance'] = substance_obj

        resp = self.testapp.post_json('/spill', params=self.req_data)

        req_data = resp.json_body

        # create a sparse substance
        elem_type = dict([(k, v)
                          for k, v in req_data['substance'].items()
                          if k in ('id', 'obj_type')])
        req_data['substance'] = elem_type

        self.perform_updates(req_data)

        resp = self.testapp.put_json('/spill', params=req_data)
        self.check_updates(resp.json_body)

    def perform_updates(self, json_obj):
        '''
            The Spill object is pretty much just a container for the Release
            and Substance objects, and has no direct data properties
            that we can really tweak.
        '''

    def check_updates(self, json_obj):
        '''
            The Spill object is pretty much just a container for the Release
            and Substance objects, and has no direct data properties
            that we can really tweak.
        '''


class SpillNestedTests(FunctionalTestBase):
    '''
        Tests out the nested object creation for the Gnome Spill object API
    '''
    req_data = {'obj_type': 'gnome.spills.spill.Spill',
                'name': 'What a Name',
                'on': True,
                'release': {'obj_type': 'gnome.spills.release.PointLineRelease',
                            'num_elements': 1000,
                            'num_released': 84,
                            'release_time': '2013-02-13T09:00:00',
                            'end_release_time': '2013-02-13T15:00:00',
                            'start_time_invalid': False,
                            'end_position': [144.664166, 13.441944, 0.0],
                            'start_position': [144.664166, 13.441944, 0.0],
                            },
                'substance': {'obj_type': 'gnome.spills.substance.NonWeatheringSubstance',
                              'windage_range': [0.01, 0.04],
                              'windage_persist': 900,
                              },
                }

    def test_get_valid_id(self):
        resp1 = self.testapp.post_json('/spill', params=self.req_data)

        obj_id = resp1.json_body['id']
        resp2 = self.testapp.get(f'/spill/{obj_id}')

        #print
        #pp.pprint(resp2.json_body)

        spill_body = resp2.json_body
        assert 'id' in spill_body
        assert 'id' in spill_body['release']
        assert 'id' in spill_body['substance']

        obj_id = spill_body['release']['id']
        resp2 = self.testapp.get(f'/release/{obj_id}')
        assert 'id' in resp2.json_body

        obj_id = spill_body['substance']['id']
        resp2 = self.testapp.get(f'/substance/{obj_id}')
        assert 'id' in resp2.json_body


    def test_put_valid_id(self):
        resp1 = self.testapp.post_json('/spill', params=self.req_data)

        obj_id = resp1.json_body['id']
        resp2 = self.testapp.get(f'/spill/{obj_id}')

        req2 = resp2.json_body
        req2['on'] = False
        req2['release']['num_elements'] = 200
        req2['substance']['windage_range'] = [0.1, 0.2]

        resp3 = self.testapp.put_json('/spill', params=req2)
        upd_body = resp3.json_body
        assert upd_body['on'] == False
        assert upd_body['release']['num_elements'] == 200
        assert upd_body['substance']['windage_range'] == [0.1, 0.2]
