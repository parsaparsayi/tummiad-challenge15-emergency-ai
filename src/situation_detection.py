import streamlit as st
from transformers import pipeline

# Cache the model so it loads only once
@st.cache_resource
def load_classifier():
    return pipeline(
        "zero-shot-classification",
        model="facebook/bart-large-mnli"
    )

classifier = load_classifier()

CANDIDATE_LABELS = [
    "person trapped and unable to move",
    "person seriously injured",
    "person bleeding",
    "fire or heavy smoke present",
    "gas leak or chemical danger",
    "person calling for help or in distress",
    "no emergency situation"
]


def detect_situation(text):
    """
    Improved zero-shot situation detection (multi-label).
    """

    result = classifier(
        text,
        CANDIDATE_LABELS,
        multi_label=True
    )

    labels = result["labels"]
    scores = result["scores"]

    top_label = labels[0]
    top_score = scores[0]

    if "trapped" in top_label:
        situation = "trapped"
    elif "injury" in top_label or "bleeding" in top_label:
        situation = "bleeding"
    elif "fire" in top_label:
        situation = "fire"
    elif "gas" in top_label:
        situation = "gas"
    elif "distress" in top_label:
        situation = "distress"
    else:
        situation = "unknown"

    return situation, top_score
