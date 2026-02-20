import librosa
import numpy as np


def detect_audio_stress(audio_path):
    """
    Detect stress level from audio using acoustic features.
    Returns stress_score (0-100).
    """

    y, sr = librosa.load(audio_path, sr=16000)

    # --- Pitch extraction ---
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)

    pitch_values = pitches[magnitudes > np.median(magnitudes)]
    pitch_values = pitch_values[pitch_values > 0]

    if len(pitch_values) > 0:
        mean_pitch = np.mean(pitch_values)
        pitch_std = np.std(pitch_values)
    else:
        mean_pitch = 0
        pitch_std = 0

    # --- Energy (RMS) ---
    rms = librosa.feature.rms(y=y)
    mean_energy = np.mean(rms)

    # --- Normalize features ---
    pitch_score = min(mean_pitch / 300, 1) * 30   # scaled
    variability_score = min(pitch_std / 100, 1) * 20
    energy_score = min(mean_energy * 10, 1) * 30

    stress_score = pitch_score + variability_score + energy_score

    stress_score = max(0, min(100, stress_score))

    return round(stress_score, 2)
