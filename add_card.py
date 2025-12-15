import os
import argparse
import time
import json
import shutil

parser = argparse.ArgumentParser()
parser.add_argument('-a', help="Audio File")
parser.add_argument('-c', help="Card Number")
args = parser.parse_args()

if args.a == None or args.c == None:
    print("Please pass a card number and Audio File")
    # time.sleep(1)
    exit()

if not os.path.exists(args.a):
    print("File does not exist!")
    # time.sleep(2)
    exit()

file_desc = input("Please input a Description for this file\n")

file_serial = str(int(time.time()))
file_serial_full = file_serial+".wav"

data = {
    "card_id":str(args.c).strip(),
    "filename":file_desc.strip(),
    "file_serial":file_serial_full
}

if not str(args.a).lower().endswith(".wav"):
    print("Please pass a WAV file only")
    exit()

shutil.move(args.a,file_serial_full)

if os.path.exists(file_serial_full):
    with open(f"{file_serial}.json","w") as f:
        json.dump(data, f, indent = 2)
