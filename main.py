#!/usr/bin/env python3

import SQLite
import time
import pyaudio
import wave
import sys
import termios
import tomllib

with open("/root/cards/config.toml","rb") as f:
    data = tomllib.load(f)
f.close()

DATABASE = data["database"]

def play_wav_file(wav_filepath: str):
    with wave.open(wav_filepath, 'rb') as wf:
        def callback(in_data, frame_count, time_info, status):
            data = wf.readframes(frame_count)
            # if keyboard.is_pressed('esc'):
                # p.terminate()
                # return(None,pyaudio.paContinue)
            return (data, pyaudio.paContinue)

        # Instantiate PyAudio and initialize PortAudio system resources (2)
        p = pyaudio.PyAudio()

        # Open stream using callback (3)
        stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
                        channels=wf.getnchannels(),
                        rate=wf.getframerate(),
                        output=True,
                        stream_callback=callback)

        # Wait for stream to finish (4)
        while stream.is_active():
            time.sleep(0.1)

        # Close the stream (5)
        stream.close()

        # Release PortAudio system resources (6)
        p.terminate()
        time.sleep(0.5)

while True:
    try:
        termios.tcflush(sys.stdin,termios.TCIOFLUSH)
    except:
        pass
    input_card = input("Input Card Number:\n")

    query = f"Select full_filepath from master where card_id = '{input_card.strip()}' limit 1;"
    res = SQLite.execSQL(DATABASE,query)

    if not res:
        print("Card does not exist!\n")
        time.sleep(1)
    elif len(res) < 1:
        print("Card does not exist!\n")
        time.sleep(1)
    else:
        full_filepath = data["audio_location"]+res[0]["full_filepath"]
        print(full_filepath)
        play_wav_file(full_filepath)
