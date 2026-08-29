import json
from pathlib import Path

BASE_FILE= Path("parcels.json")


def parcels_load():
    # load from parcels.json

    if not BASE_FILE.exists():
        return[]

    try:
        with BASE_FILE.open("r", encoding='utf-8') as file:
            parcels = json.load(file)

            if not isinstance(parcels, list):
                raise ValueError("Not a valid parcel data")

            return parcels
    except (json.JSONDecodeError, OSError, ValueError):
        print("400 - the parcel book cannot be read")
        print("400 - you have to start the window with empty book")
        return []


def parcels_save(parcels):
# save it to parcels.json 


 try:
     with BASE_FILE.open("w", encoding="utf-8") as file:
      json.dump(parcels, file, indent=2)

     return True  

 except OSError:
     return False






        