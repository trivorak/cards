# Python Audio Player - kids toy

A kids toy to play audio based on scanning barcodes to scratch the itch of players that exist on the market that uses RFID to play books or songs. 

**Production** verion is running on Alpine Linux on a Raspberry Pi Zero W. 

Cron job takes care of file ingestion and main.py starts on boot using Open-RC and other features in Alpine Linux.
This project is just the working code to have the player running with a sqlite3 database backend to point to the file location on the machine itself.

### Simple Outline of Scripts
- **main.py** - The main script thats running on the toy waiting for input
- **ingest_main.py** - The main script that looks for staged files and moves them to the right folder location and handles the SQL inserts/updates cron on the alpine box calls this script directly
    - **ingest_data.py** is used inside of ingest_main.py
- **SQLite3.py** - My basic library used for simple sql functions inside of sqlite3 
- **add_card.py** - Script run by parents to point to a file and get a file and json object to upload to the toy linux machine in the staged folder for the "automation" to insert into the system/database
- **config.toml** - the config file used to point to the *audio*, *errors*, *ingest*, *processed*, and database file*. Script uses this to get absolute file locations.

## To-Do

- [ ] Add a button to the pi's GPIO to handle stopping playback
- [ ] Add a battery to the pi so that it can be portable
- [ ] 3D model and enclosure to make it more ... "Don't shock yourself" ... kid friendly