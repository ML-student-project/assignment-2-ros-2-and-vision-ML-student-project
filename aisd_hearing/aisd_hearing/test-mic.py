#!/usr/bin/env python

import pyaudio

#
#   records default mic.
#   
#   To playback:
#       aplay output.wav 
#
#
#

def list_microphones():
    p = pyaudio.PyAudio()
    print("Available Microphones:")
    print("-" * 40)
    
    for i in range(p.get_device_count()):
        try:
            device_info = p.get_device_info_by_index(i)
            
            # Check if device has input channels (microphone)
            if device_info.get('maxInputChannels', 0) > 0:
                print(f"Index: {i}")
                print(f"Name: {device_info.get('name')}")
                print(f"Channels: {device_info.get('maxInputChannels')}")
                print(f"Sample Rate: {int(device_info.get('defaultSampleRate'))} Hz")
                print("-" * 40)

                device_name = device_info.get('name')
                if device_name == "default":
                    device_index = i

        except Exception as e:
            print(f"Error reading device {i}: {e}")
    
    return device_index


def record_microphones(p_device_index):
    import wave

    # Configuration
    FORMAT = pyaudio.paInt16
    CHANNELS = 32 #1
    RATE = 44100 
    CHUNK = 1024
    RECORD_SECONDS = 5
    WAVE_OUTPUT_FILENAME = "output.wav"
    INPUT_DEVICE_INDEX = p_device_index  # Replace with your microphone's index

    # Initialize PyAudio
    audio = pyaudio.PyAudio()

    # Open stream
    stream = audio.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        input_device_index=INPUT_DEVICE_INDEX,
        frames_per_buffer=CHUNK
    )

    print("Recording...")
    frames = []

    # Record audio
    for _ in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)

    print("Finished recording.")

    # Stop and close stream
    stream.stop_stream()
    stream.close()
    audio.terminate()

    # Save to WAV file
    with wave.open(WAVE_OUTPUT_FILENAME, 'wb') as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(audio.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b''.join(frames))   


device_index = list_microphones()   
record_microphones(device_index)