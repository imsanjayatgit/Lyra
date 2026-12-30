import subprocess
from audio.transcription import transcribe

def call_llama(prompt):
    
    call = subprocess.run([
        "llama-cli",
        "-hf","unsloth/Qwen3.5-9B-GGUF",
        "-rea","off",
        "-p",prompt
    ])
    
    output = call.stdout
    
    print(output)