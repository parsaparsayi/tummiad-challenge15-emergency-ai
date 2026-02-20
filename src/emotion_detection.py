import streamlit as st
from transformers import pipeline


# Cache emotion model so it loads only once
@st.cache_resource
def load_emotion_model():
    return pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base",
        top_k=1
    )


emotion_classifier = load_emotion_model()


def detect_emotion(text):
    """
    Detect emotion from transcript.
    """

    result = emotion_classifier(text)

    label = result[0][0]["label"]
    score = result[0][0]["score"]

    return label, score
