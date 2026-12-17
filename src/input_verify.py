from pydantic import BaseModel,ValidationError,AliasChoices,Field
import json
from datetime import datetime

class user_info(BaseModel):
    username: str
    platform: str
    conn_country: str
    

class PlayEvent(BaseModel):
    ts: datetime | None = Field(default=None,validation_alias=AliasChoices("endTime", "ts", "timestamp"))
    ms_played: int = Field(validation_alias=AliasChoices("msPlayed", "ms_played"))
    ip_addr_decrypted: str | None = None
    user_agent_decrypted: str | None = None
    master_metadata_track_name: str | None = None
    master_metadata_album_artist_name: str | None = None
    master_metadata_album_album_name: str | None = None
    spotify_track_uri: str | None = None
    episode_name: str | None = None
    episode_show_name: str | None = None
    spotify_episode_uri: str | None = None
    reason_start: str = None
    reason_end: str = None
    shuffle: bool = False
    skipped: bool = False
    offline: bool = False
    offline_timestamp: int |str | None = None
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