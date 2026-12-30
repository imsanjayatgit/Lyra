import subprocess
from audio.recorder import record_audio

def transcribe():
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