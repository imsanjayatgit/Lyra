import sounddevice as sd
import scipy.io.wavfile as wave
import time

def record_audio(duration = 10,sample_rate = 16000):
    print("Recording will start in 2s!")
    
    time.sleep(2)
    
    print("Recording Started")
    
    audio = sd.rec(
        int(duration*sample_rate),
        channels=1,
        dtype='int16',
        samplerate=sample_rate
    )
    
    sd.wait()
    print("Recording Completed!")
    filepath = "C:/Users/imusa/Lyra/recordings/raw_recording.wav"
    
    wave.write(filepath,sample_rate,audio)
