import librosa
import noisereduce as nr
import soundfile as sf
import os


def load_and_clean_audio(input_path, output_path=None):
    """
    Loads an audio file, resamples to 16kHz,
    applies simple noise reduction,
    and optionally saves cleaned audio.
    """

    print("Loading audio...")
    y, sr = librosa.load(input_path, sr=16000)

    print("Reducing noise...")
    reduced_noise = nr.reduce_noise(y=y, sr=sr)

    if output_path:
        sf.write(output_path, reduced_noise, sr)
        print(f"Cleaned audio saved to {output_path}")

    return reduced_noise, sr
