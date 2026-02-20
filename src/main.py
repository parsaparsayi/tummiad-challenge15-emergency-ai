from audio_processing import load_and_clean_audio
from speech_to_text import transcribe_audio
from situation_detection import detect_situation
from message_generator import generate_message
from emotion_detection import detect_emotion
import os
from urgency_scoring import compute_urgency
from audio_emotion import detect_audio_stress



if __name__ == "__main__":
    base_dir = os.path.dirname(__file__)

    input_audio = os.path.join(base_dir, "..", "data", "sample.wav")
    cleaned_audio = os.path.join(base_dir, "..", "data", "cleaned.wav")

    if not os.path.exists(input_audio):
        print("File not found:", input_audio)
    else:
        waveform, sr = load_and_clean_audio(input_audio, cleaned_audio)


        audio_stress = detect_audio_stress(cleaned_audio)

        print(f"\nAudio Stress Score: {audio_stress}/100")

        if audio_stress < 30:
            stress_level = "CALM"
        elif audio_stress < 60:
            stress_level = "STRESSED"
        else:
            stress_level = "HIGH STRESS"

        print(f"Audio Stress Level: {stress_level}")


        transcript = transcribe_audio(cleaned_audio)

        print("\nTranscript:")
        print(transcript)

        situation, situation_conf = detect_situation(transcript)
        print(f"\nDetected Situation: {situation} (confidence: {situation_conf:.2f})")

        print("\nDetected Situation:", situation)

        emotion, confidence = detect_emotion(transcript)
        print(f"\nDetected Emotion: {emotion} (confidence: {confidence:.2f})")

        urgency = compute_urgency(
            situation,
            emotion,
            confidence,
            audio_stress
        )


        print(f"\nUrgency Score: {urgency}/100")

        # Severity label
        if urgency < 30:
            level = "LOW"
        elif urgency < 60:
            level = "MEDIUM"
        elif urgency < 80:
            level = "HIGH"
        else:
            level = "CRITICAL"

        print(f"Urgency Level: {level}")

        message = generate_message(situation, emotion)
        print("\nEmergency Instruction:")
        print(message)

        print("\nProcessing complete.")
