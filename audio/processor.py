
import numpy as np
import noisereduce as nr
import soundfile as sf
from scipy.signal import butter, sosfiltfilt


def clean_audio(input_file, output_file):

    # Read recorded audio
    audio, sample_rate = sf.read(input_file)

    # Convert stereo to mono if necessary
    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)

    # Remove very low and very high frequencies
    sos = butter(
        4,
        [80, 7500],
        btype="bandpass",
        fs=sample_rate,
        output="sos"
    )

    filtered_audio = sosfiltfilt(sos, audio)

    # Estimate and reduce background noise
    cleaned_audio = nr.reduce_noise(
        y=filtered_audio,
        sr=sample_rate,
        stationary=False,
        prop_decrease=0.8
    )

    # Normalize audio without clipping
    peak = np.max(np.abs(cleaned_audio))

    if peak > 0:
        cleaned_audio = cleaned_audio / peak * 0.9

    # Save processed audio
    sf.write(output_file, cleaned_audio, sample_rate)

    print("Audio cleaned successfully!")


if __name__ == "__main__":
    clean_audio(
        "recordings/recording.wav",
        "recordings/cleaned.wav"
    )
