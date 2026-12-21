import unittest, logging, os
import json, jsonschema

from testutils import test_setup
logger = logging.getLogger()
logger.setLevel(logging.getLevelName(os.environ.get("LOG_LEVEL", "DEBUG")))

# test specific imports
from handler import handler

logging.disable(logging.CRITICAL)

class ResponseTestCase(unittest.TestCase):
    def setUp(self):
        pass

    def test_response(self):
        #if "SKIP_INTEGRATION_TESTS" in os.environ: print("skipped ..."); return

        event = test_setup.event("api-gateway-event-song-sample")

        r = handler.handler(event)
        entity    = "song"
        mode      = "endpoint"
        resp_type = "collection"

        # load the schema from our schemas folder
        edms = "../../edm-schemas"
        if mode == "endpoint":
          schemafile = edms + f"/{entity}/{entity}-{mode}-{resp_type}-schema.json"
        else:
          schemafile = edms + f"/{entity}/{entity}-{mode}-schema.json"
        with open(schemafile) as f:
            schema = json.load(f)

        # parse the body string to actual json
        body = json.loads(r["body"])

        # compare
        t = jsonschema.validate(instance=body, schema=schema)

        self.assertIsNone(t, f"Body should validate against {schemafile}.")
