import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import os
from dataclasses import dataclass

load_dotenv()

@dataclass(frozen=True)
class Track:
    id: str
    name: str
    artist: str

def get_required_env(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise RuntimeError(
            f"Missing required environment variable: {name}"
        )

    return value

def create_spotify_connection() -> spotipy.Spotify:
    sp_oauth = SpotifyOAuth(
        client_id=get_required_env("CLIENT_ID"),
        client_secret=get_required_env("CLIENT_SECRET"),
        redirect_uri=get_required_env("REDIRECT_URI"),
        scope="user-read-currently-playing"
    )

    return spotipy.Spotify(auth_manager=sp_oauth)

def get_current_track(sp: spotipy.Spotify) ->  Track | None:
    current_track = sp.current_user_playing_track()

    if not current_track:
        return None

    item = current_track.get("item")

    if not item or item.get("type") != "track":
        return None

    return Track(
        id = item["id"],
        name = item["name"],
        artist = item["artists"][0]["name"]
    )
