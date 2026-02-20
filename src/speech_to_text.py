import streamlit as st
import whisper


# Cache Whisper model so it loads only once
@st.cache_resource
def load_whisper_model(model_size="base"):
    return whisper.load_model(model_size)


def transcribe_audio(audio_path):
    """
    Transcribe audio using cached Whisper model.
    """

    model = load_whisper_model()

    result = model.transcribe(
        audio_path,
        language="en"  # you can change if needed
    )

    return result["text"]
