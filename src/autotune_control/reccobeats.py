import requests

MAJOR_MODE = 1
MINOR_MODE = 0
RECCO_BEATS_URL = "https://api.reccobeats.com/v1/audio-features"
RECCO_BEATS_KEY_MAP = {
    0: "C",
    1: "Db",
    2: "D",
    3: "Eb",
    4: "E",
    5: "F",
    6: "Gb",
    7: "G",
    8: "Ab",
    9: "A",
    10: "Bb",
    11: "B"
}

def get_major_key(key_int: int, mode: int) -> str:
    #Convert minor keys to major
    if mode == MINOR_MODE:
        key_int = (key_int + 3) % 12

    return RECCO_BEATS_KEY_MAP[key_int]

def get_track_key(track_id: str, session: requests.Session) -> str | None:
    try:
        response = session.get(RECCO_BEATS_URL, params={"ids": track_id}, timeout=5)
        response.raise_for_status()
        
        data = response.json()
        content = data["content"]
        
        if not content:
            return None

        key_int = content[0]["key"]
        key_mode = content[0]["mode"]

        return get_major_key(key_int, key_mode)
    
    except requests.RequestException as e:
        print(f"ReccoBeats request failed: {e}")
        return None
    except (ValueError, KeyError, IndexError, TypeError) as e:
        print(f"Unexpected ReccoBeats response: {e}")
        return None
