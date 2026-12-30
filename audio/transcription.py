import subprocess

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
        transcribed = result.stdout
        print(result.stdout)
        return transcribed
    else:
        print("Error : ")
        return result.stderr