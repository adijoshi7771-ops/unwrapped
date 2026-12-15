import json
import pandas as pd
def user_details() :
    with open("/home/aditya/unwrapped/data/raw/data_sample/sample_data_podcast.json","r") as file: 
        l=json.load(file)
    print("------------------------------------------------------------------------")
    print("                     User  details")
    print("------------------------------------------------------------------------")
    print(f"{'username':<30} :{l[0]["username"]}")
    print(f"{'streaming platform':<30} :{l[0]["platform"]}")
    print(f"{'country':<30} :{l[0]["conn_country"]}")
    print(f"{'ip address':<30} :{l[0]["ip_addr_decrypted"]}")
    print(f"{'user agent':<30} :{l[0]["user_agent_decrypted"]}")

user_details()


def playback_details():
    with open("/home/aditya/unwrapped/data/raw/data_sample/sample_data_podcast.json","r") as file: 
        l=json.load(file)
    for i in l:
        print("------------------------------------------------------------------------")
        print("                     Playback  details")
        print("------------------------------------------------------------------------")
        print(f"{'Track name':<30} :{i.get("master_metadata_track_name","")}")
        print(f"{'Album artist name' :<30} :{i.get("master_metadata_album_artist_name","")}")
        print(f"{'Album name' :<30} :{i.get("master_metadata_album_album_name","")}")
        print(f"{'Track uri' :<30} :{i.get("spotify_track_uri","")}")
        print(f"{'Time stamp':<30} :{str(i.get("ts","")).ljust(20)}")
        print(f"{'Milliseconds played':<30} :{i.get("ms_played","")}")
        print(f"{'Is shuffled' :<30} :{i.get("shuffle","")}")
        print(f"{'Is skipped' :<30} :{i.get("skipped","")}")
        print(f"{'Is offline' :<30} :{i.get("offline","")}")
        print(f"{'Is incognito' :<30} :{i.get("incognito_mode","")}")

playback_details()

with open("/home/aditya/unwrapped/data/raw/data_sample/sample_data_podcast.json","r") as file: 
        l=json.load(file)
        df=pd.DataFrame(l)
        print(df.info)
        print(df.describe)