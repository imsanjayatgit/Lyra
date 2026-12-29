import subprocess
import numpy as np
import scipy.io.wavfile as wave
import time
import sounddevice as sd

duration = 10
sample_rate = 16000

print("Recording Will Start in 2s!")

time.sleep(2)

print("Recording Started")

audio = sd.rec(
    int(duration*sample_rate),
    channels= 1,
    samplerate= sample_rate,
    dtype='int16'
)

sd.wait()

print("Recording Completed!")

filepath = "C:/Users/imusa/Lyra/recordings/recording.wav"

wave.write(filepath,sample_rate,audio)

result = subprocess.run([
    "./whisper.cpp/build/bin/Release/whisper-cli.exe",
    "-m","./models/ggml-small.en.bin",
    "-f","./recordings/recording.wav"
],
    capture_output=True,
    text =True)

if result.returncode == 0:
    print("Whisper Output : ")
    print(result.stdout)
else:
    print("Error : ")
    print(result.stderr)