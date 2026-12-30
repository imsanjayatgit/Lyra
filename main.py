from audio.microphone import record_audio
from audio.transcription import transcribe
from brain.llama import call_llama

record_audio()
transcribe()
call_llama()