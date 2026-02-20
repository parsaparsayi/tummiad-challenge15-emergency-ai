def compute_urgency(situation, emotion, emotion_confidence, audio_stress):
    """
    Compute urgency score using:
    - Situation severity
    - Text emotion
    - Audio stress
    """

    situation_scores = {
        "unknown": 20,
        "distress": 40,
        "trapped": 70,
        "bleeding": 80,
        "fire": 90,
        "gas": 85,
        "lost": 35
    }

    base_score = situation_scores.get(situation, 20)

    # Text emotion boost
    emotion_boost = {
        "fear": 15,
        "anger": 10,
        "sadness": 10,
        "neutral": 0,
        "joy": -5
    }

    boost = emotion_boost.get(emotion, 0) * emotion_confidence

    # Audio stress contributes up to 20 points
    stress_contribution = (audio_stress / 100) * 20

    urgency_score = base_score + boost + stress_contribution

    urgency_score = max(0, min(100, urgency_score))

    return round(urgency_score, 2)
