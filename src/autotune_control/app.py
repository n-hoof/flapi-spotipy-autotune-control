from .spotify import create_spotify_connection, get_current_track
from .flstudio import set_up_flapi_connection, change_key
from .reccobeats import get_track_key
import requests
import time


def main():
    sp = create_spotify_connection()
    http = requests.Session()

    if set_up_flapi_connection():

        previous_track_id = None

        while True:
            try:
                current_track = get_current_track(sp)

                if current_track is None:
                    print("No track currently playing")
                    break

                if current_track.id != previous_track_id:
                    print(f"Track changed to: {current_track.name} - {current_track.artist}")
                    track_key = get_track_key(current_track.id, http)

                    if track_key is None:
                        print(f"Key not found")
                    else:
                        change_key(track_key)
                    previous_track_id = current_track.id

                time.sleep(5)

            except Exception:
                raise