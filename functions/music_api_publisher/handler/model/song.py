import logging
logger = logging.getLogger()
import requests
import os
# easikit imports
from easiutils import exceptions as er
from easireqs import tokens

from awsutils import secrets

def retrieve():

    client_secret = secrets.get_secret("CLIENT_SECRET")
    # generate JWT and add to header for API
    token = tokens.azure_token( client_secret=client_secret )["access_token"]

    headers = { "Authorization": "Bearer " + token}         

    # generate URI and call API
    uri = os.environ["BACKEND_URI"] + "/song"
    rqsp = requests.post(uri, headers=headers)


    # extract response payload as dictionary
    data = rqsp.json()

    # pass to process_response
    result = process_response(data)
    #pass response of processing back to service
    return result
    


def process_response(data):
    result = []
    for record in data["DATA"]["songs"]:
        result.append(create_entity(record))
    return result

def create_entity(record):
    entity = {
          "identifier": record["sng_id"],
          "name": record["sng_name"],
          "artist": {
            "identifier": record["art_id"],
            "name": record["art_name"]
          }
    }

    return entity
