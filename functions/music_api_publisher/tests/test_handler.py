import unittest, logging, os
import json

from testutils import test_setup
logger = logging.getLogger()
logger.setLevel(logging.getLevelName(os.environ.get("LOG_LEVEL", "DEBUG")))

# test specific imports
from handler import handler

logging.disable(logging.CRITICAL)

class FullHandlerTestCase(unittest.TestCase):

    def setUp(self):
        pass

    def test_full_handler(self):
        #if "SKIP_INTEGRATION_TESTS" in os.environ: print("skipped ..."); return

        event = test_setup.event("api-gateway-event-song-sample")

        r = handler.handler(event)
        #print(json.loads(r["body"]))
        
        self.assertEqual(r['statusCode'], 200, "Status code should be 200.")

        body = json.loads(r["body"])
        self.assertIn("response", body, "Body should contain 'response'")
