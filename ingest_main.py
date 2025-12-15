import os
import tomllib

import ingest_data as id

# Load config settings
with open("config.toml", "rb") as f:
    data = tomllib.load(f)
f.close()

folder_location = data["ingest_location"]

# Exit program if ingest location is incorrect
if not os.path.isdir(folder_location):
    print("nothing here")
    exit()

for root, dir, file in os.walk(folder_location,topdown=True):
    for f in file:
        if os.path.splitext(f)[1].lower() == ".json":
            id.process_file(f)
