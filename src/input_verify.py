from pydantic import BaseModel,ValidationError
import json
from datetime import datetime

class user_info(BaseModel):
    username: str
    platform: str
    conn_country: str
    

class PlayEvent(BaseModel):
    ts: datetime | None = None
    ms_played: int
    ip_addr_decrypted: str | None = None
    user_agent_decrypted: str | None = None
    master_metadata_track_name: str | None = None
    master_metadata_album_artist_name: str | None = None
    master_metadata_album_album_name: str | None = None
    spotify_track_uri: str | None = None
    episode_name: str | None = None
    episode_show_name: str | None = None
    spotify_episode_uri: str | None = None
    reason_start: str
    reason_end: str
    shuffle: bool
    skipped: bool
    offline: bool
    offline_timestamp: int |str | None
    incognito_mode: bool=False


def verify_input():
    #verifies any discrepancy in data for songs(video and audio)
    with open("/home/aditya/unwrapped/data/raw/data_sample/sample_data_podcast.json","r") as file: 
        history=json.load(file)
    records = history if isinstance(history, list) else [history]
    for idx,record in enumerate(records):
        try:
            user_info(**record)  
        except ValidationError as e:
            print(f"Row {idx} validation failed ",e.errors())
    for idx,record in enumerate(records):
        try:
            PlayEvent(**record)  
        except ValidationError as e:
            print(f"Row {idx} validation failed ",e.errors())



if __name__ == "__main__":
    verify_input()