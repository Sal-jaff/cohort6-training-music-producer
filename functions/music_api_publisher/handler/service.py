import logging
logger = logging.getLogger()

# easikit imports
from easiutils import service as sv, exceptions as er

# project specific imports
from handler.model import song

# replace get_<entity> with the name of actual resource
def get_song():
    with sv.handle_request() as h:

        data = song.retrieve()
        h.resp = { "body": data, "entity": "song" }

    return h.resp


