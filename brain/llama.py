import subprocess
from audio.transcription import transcribe

def call_llama(transcribed):
    
    call = subprocess.run([
        "llama-cli",
        "-hf","unsloth/Qwen3.5-9B-GGUF",
        "-rea","off",
        "-p",transcribed,
    ])
    
    output = call.stdout
    
    print(output)