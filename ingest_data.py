import json
import os
import shutil
import tomllib

import SQLite

with open("config.toml", "rb") as f:
    config = tomllib.load(f)
f.close()


DATABASE = config["database"]


def process_file(json_file: str):
    """
    Takes the Json file that needs to be processed
    """
    file_full_path = config["ingest_location"] + json_file
    print(file_full_path)

    with open(file_full_path, "r") as f:
        data = json.load(f)
    f.close()

    card_check = card_id_has_record(data["card_id"])
    source_file_path = config["ingest_location"] + data["file_serial"]
    dest_file_path = config["audio_location"] + data["file_serial"]
    processed_file_location = config["processed_location"] + json_file

    if not check_file(file_full_path):
        return

    if not check_file(source_file_path):
        error_full_path = config["errors"] + json_file
        move_file(file_full_path, error_full_path)
        return
    
    if not card_check:
        move_file(source_file_path, dest_file_path)
        if not check_file(dest_file_path):
            return
            
        move_file(file_full_path, processed_file_location)
        sql_data = {
            "card_id": data["card_id"],
            "filename": data["filename"],
            "full_filepath": data["file_serial"],
        }
        col = sql_data.keys()
        val = sql_data.values()
        SQLite.insert_into(DATABASE, "master", col, val)

    if card_check:
        move_file(source_file_path, dest_file_path)
        if not check_file(dest_file_path):
            return
        move_file(file_full_path, processed_file_location)
        query = f"""
            insert into master_hist(card_id, filename, full_filepath)
            select card_id, filename, full_filepath from master where card_id = '{data["card_id"]}';
        """
        SQLite.execSQLChange(DATABASE, query)
        update_query = f"""
                        UPDATE master
                            set filename = '{data["filename"]}'
                            ,full_filepath='{data["file_serial"]}'
                        where card_id = '{data["card_id"]}' """
        SQLite.execSQLChange(DATABASE, update_query)


def card_id_has_record(card_id: str) -> bool:
    """
    Checks in the database if there's a record for the card_id

    Returns:
        boolean
    """
    query = f"Select * from master where card_id = '{card_id}';"
    exec_query = SQLite.execSQL(DATABASE, query)
    if exec_query == None:
        return False
    if len(exec_query) == 0:
        return False
    if len(exec_query) > 0:
        return True


def check_file(filename: str) -> bool:
    """
    Verifies if the file exist on the filesystem
    """
    return os.path.isfile(filename)


def move_file(file_path: str, dest_path: str) -> None:
    """
    Moves file to destination
    """
    shutil.move(file_path, dest_path)
