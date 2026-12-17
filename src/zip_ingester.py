import zipfile
from json import load
from pathlib import Path
from input_verify import PlayEvent
from os import getenv
from dotenv import load_dotenv

load_dotenv()



class ingester():
    def __init__(self,path_zip) -> None:
        self.zip_path = Path(path_zip)
        if not self.zip_path.exists():
            raise FileNotFoundError(f"Spotify archive not found at: {self.zip_path}")
    
    def ingest(self) -> list[PlayEvent]:
        events: list[PlayEvent] = []
        password = getenv("SPOTIFY_ZIP_PASSWORD")
        with zipfile.ZipFile(self.zip_path,"r") as zf:
            if password:
                zf.setpassword(password.encode("utf-8"))
            for member_name in zf.namelist():
                if member_name.endswith("/"):continue
                filename =Path(member_name).name
                if filename.startswith("StreamingHistory_"):
                    if filename.endswith(".json"):
                        with zf.open(member_name) as f:
                            raw_records = load(f)
                        for file in raw_records:
                            events.append(PlayEvent.model_validate(file))
        return events



    def extract_unique_trackid(self, events:list[PlayEvent])-> set[str]:
        return {
            event.spotify_track_uri.removeprefix("spotify:track:")
            for event in events
            if event.spotify_track_uri is not None and event.spotify_track_uri.strip()
        }
 


if __name__ == "__main__":
    raw_dir = Path("./data/raw")
    all_zips = sorted(raw_dir.rglob("*.zip"))

    if not all_zips:
        raise FileNotFoundError("place the .zip file in data/raw ")


    all_files = ingester(all_zips[0])
    events= all_files.ingest()
    valid_music_plays = [  e for e in events if e.spotify_track_uri is not None     ]
    unique_track_ids = all_files.extract_unique_trackid(events)

    print(f"Archive parsed:      {all_zips[0].name}")
    print(f"Total raw events:    {len(events)}")
    print(f"Valid music plays:   {len(valid_music_plays)}")
    print(f"Unique track IDs:    {len(unique_track_ids)}")



