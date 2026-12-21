import unittest, logging, os
from unittest.mock import patch
import json, jsonschema

from testutils import test_setup
logger = logging.getLogger()
logger.setLevel(logging.getLevelName(os.environ.get("LOG_LEVEL", "DEBUG")))

# easiutils imports
from easiutils import exceptions as er

# test specific imports
from handler import service

logging.disable(logging.CRITICAL)

class ServiceTestCase(unittest.TestCase):
    def setUp(self):
        pass

    def test_service_get_song(self):
        if "SKIP_INTEGRATION_TESTS" in os.environ: print("skipped ..."); return

        r = service.get_song()

        self.assertIn("body", r, "Response should have body field")
        self.assertIn("entity", r, "Response should have entity field")
        self.assertEqual(r["entity"], "song", "Entity should be song")
        self.assertIn("artist",r["body"][0], "Records should contain artist attributes")


  