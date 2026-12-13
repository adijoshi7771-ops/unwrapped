# 1. Import os, load_dotenv (from dotenv), spotipy, and SpotifyOAuth (from spotipy.oauth2)
import os
from pathlib import Path
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyPKCE

#scopes define the scope of access of data 
#user-top-read give access to data about tracks and artists
SCOPES = "user-read-private user-top-read"
# load environment variables from .env

load_dotenv()
#provide a path for cache
CACHE_PATH=Path(".cache-pkce")



def validate_config():
    #checking whether the required variables are present
    if not os.getenv("SPOTIPY_CLIENT_ID") or not os.getenv("SPOTIPY_REDIRECT_URI"):
        raise ValueError("client id not present in .env")
    
def get_spotify_client() -> spotipy.Spotify :
    """
    Initializes the Spotify client using PKCE (Proof Key for Code Exchange).
    
    This handles:
    1. Opening the browser for login (if not cached).
    2. Spawning the local server to catch the callback.
    3. Caching the token locally (.cache file).
    4. Automatically refreshing the token when it expires.
    """
    validate_config()
    auth_manager = SpotifyPKCE(
        client_id=os.getenv("SPOTIPY_CLIENT_ID"),
        redirect_uri=os.getenv("SPOTIPY_REDIRECT_URI"),
        scope=SCOPES,
        cache_path=str(CACHE_PATH),
    )
    return spotipy.Spotify(auth_manager=auth_manager)

    # We pass the manager to the client. 
    # The client will use the manager to refresh tokens automatically
    # whenever a request is made and the current token is expired.

if __name__ == "__main__":
    sp = get_spotify_client()
    user = sp.current_user()
    print(f"Authenticated as: {user['display_name']} (ID: {user['id']})")



