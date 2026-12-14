import tempfile
import unittest
from pathlib import Path
from x11vnc_viewer import credential_id, load_json, save_json


class CoreTests(unittest.TestCase):
    def test_credentials_scoped(self):
        profile = dict(host='SERVER', port='22', user='alice', keyfile='')
        self.assertEqual(credential_id(profile), credential_id(dict(profile, host='server')))
        for change in (dict(port='2222'), dict(user='bob'), dict(keyfile='key')):
            self.assertNotEqual(credential_id(profile), credential_id(dict(profile, **change)))

    def test_json_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'config.json'
            self.assertEqual(load_json(path, {}), {})
            save_json(path, {'host': 'server'})
            self.assertEqual(load_json(path, {}), {'host': 'server'})
            save_json(path, {'host': 'other'})
            self.assertEqual(load_json(path, {}), {'host': 'other'})
