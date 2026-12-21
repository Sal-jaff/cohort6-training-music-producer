import unittest, logging, os
import json, jsonschema

from testutils import test_setup
logger = logging.getLogger()
logger.setLevel(logging.getLevelName(os.environ.get("LOG_LEVEL", "DEBUG")))

# test specific imports
from handler.model import song

logging.disable(logging.CRITICAL)

class SongTestCase(unittest.TestCase):
    def setUp(self):
        pass


    def test_model_song_retrieve(self):
        
        if "SKIP_INTEGRATION_TESTS" in os.environ: print("skipped ..."); return
        r=song.retrieve()

        self.assertIsInstance(r,list, "Should retunn list of entities")
        self.assertEqual(len(r),200, "Should return 200 entities")

        self.assertIn("identifier", r[0],"Records should include identifier field")
        self.assertIn("artist", r[100], "Records should include art field")

    def test_model_song_process_response(self):
        data = {
                "DATA": {
                    "count": 106260,
                    "songs": [
                    {
                        "sng_id": "6IqUm14MgoKbwt6jdGBikH",
                        "sng_name": "Better Off Gone",
                        "art_id": "7tje8UB3cuR1ZfeJx2U38T",
                        "art_name": "Logan Mize"
                    }
                    ]
                }
            }
        

        r = song.process_response(data)
        t = [{
          "identifier": "6IqUm14MgoKbwt6jdGBikH",
          "name": "Better Off Gone",
          "artist": {
            "identifier": "7tje8UB3cuR1ZfeJx2U38T",
            "name": "Logan Mize"   
          }
        }]

        self.assertEqual(r, t, "SHould have created a list of enterprise records")

    def test_model_song_create_entity(self):
        record = {
        "sng_id": "3mispPuVcaDKAFhx4unVOZ",
        "sng_name": "A Brief Introduction",
        "art_id": "7EVSr3oJoGDwOzIiE4WQx3",
        "art_name": "Logan Whitehurst & The Junior Science Club"
        }

        r = song.create_entity(record)
        t={
          "identifier": "3mispPuVcaDKAFhx4unVOZ",
          "name": "A Brief Introduction",
          "artist": {
            "identifier": "7EVSr3oJoGDwOzIiE4WQx3",
            "name": "Logan Whitehurst & The Junior Science Club"   
          }
        }

        self.assertEqual(r, t, "SHould have created a enterprise structure")
