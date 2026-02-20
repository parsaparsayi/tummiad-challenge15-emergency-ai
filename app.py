import streamlit as st
import warnings
import logging
import os

from src.audio_processing import load_and_clean_audio
from src.speech_to_text import transcribe_audio
from src.situation_detection import detect_situation
from src.emotion_detection import detect_emotion
from src.audio_emotion import detect_audio_stress
from src.urgency_scoring import compute_urgency
from src.message_generator import generate_message
import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()
    
background_image = get_base64_image("assets/background.jpg")


# ---------------------------
# Clean terminal logs
# ---------------------------
warnings.filterwarnings("ignore")
logging.getLogger("transformers").setLevel(logging.ERROR)


# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Emergency AI System",
    layout="centered",
    page_icon="🚨"
)

# ---------------------------
# Custom Styling
# ---------------------------
st.markdown(f"""
<style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{background_image}");
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
        color: #e2e8f0;
    }}

    h1 {{
        text-align: center;
        color: #38bdf8;
        font-weight: 700;
    }}

    h2, h3, h4 {{
        color: #cbd5e1;
    }}

    .metric-card {{
        background-color: rgba(15, 23, 42, 0.92);
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 20px;
        color: #e2e8f0;
    }}

    .critical {{ color: #ef4444; font-weight: bold; font-size: 20px; }}
    .high {{ color: #f97316; font-weight: bold; font-size: 20px; }}
    .medium {{ color: #eab308; font-weight: bold; font-size: 20px; }}
    .low {{ color: #22c55e; font-weight: bold; font-size: 20px; }}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Title
# ---------------------------
st.title("🚨 Earthquake Emergency Voice Intelligence System")
st.markdown("Upload a voice message to analyze speaker status and emergency urgency.")

with st.expander("🧠 System Architecture Overview"):
    st.markdown("""
    ### Multi-Modal Emergency Intelligence Pipeline

    ```
    Audio Input
        ↓
    Noise Reduction
        ↓
    Speech-to-Text (Whisper)
        ↓
    Zero-Shot Situation Detection
        ↓
    Text Emotion Detection
        ↓
    Audio Stress Analysis
        ↓
    Multi-Modal Urgency Scoring
        ↓
    Context-Aware Emergency Instruction
    ```
    """)


# ---------------------------
# File Upload
# ---------------------------
uploaded_file = st.file_uploader(
    "Upload an emergency audio file (.wav)",
    type=["wav"]
)

if uploaded_file is not None:

    st.audio(uploaded_file)

    with st.spinner("Analyzing emergency voice message..."):

        # Save temporary file
        with open("temp.wav", "wb") as f:
            f.write(uploaded_file.read())

        cleaned_audio = "cleaned_temp.wav"

        # Audio cleaning
        waveform, sr = load_and_clean_audio("temp.wav", cleaned_audio)

        # Audio stress
        audio_stress = detect_audio_stress(cleaned_audio)

        # Speech-to-text
        transcript = transcribe_audio(cleaned_audio)

        # Situation detection
        situation, situation_conf = detect_situation(transcript)

        # Emotion detection
        emotion, emotion_conf = detect_emotion(transcript)

        # Urgency scoring
        urgency = compute_urgency(
            situation,
            emotion,
            emotion_conf,
            audio_stress
        )


        with st.expander("🔍 Why did the system make this decision?"):
            st.markdown(f"""
            **Situation Contribution:**  
            Base score from detected situation: `{situation}`  

            **Text Emotion Contribution:**  
            Detected emotion: `{emotion}` with confidence `{emotion_conf:.2f}`  

            **Audio Stress Contribution:**  
            Audio stress score: `{audio_stress}/100`

            The urgency score is computed by combining:
            - Situation severity
            - Emotional intensity
            - Voice stress indicators
            """)

        # Generate message
        message = generate_message(situation, emotion)


    # ---------------------------
    # Results Layout
    # ---------------------------

    st.markdown("## 📝 Transcript")
    st.markdown(f"<div class='metric-card'>{transcript}</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🎤 Audio Stress")
        st.progress(min(int(audio_stress), 100))
        st.markdown(f"<div class='metric-card'>Stress Score: {audio_stress}/100</div>", unsafe_allow_html=True)

        st.markdown("### 😟 Detected Emotion")
        st.markdown(
            f"<div class='metric-card'>{emotion} (confidence: {emotion_conf:.2f})</div>",
            unsafe_allow_html=True
        )

    with col2:
        st.markdown("### 🚧 Detected Situation")
        st.markdown(
            f"<div class='metric-card'>{situation} (confidence: {situation_conf:.2f})</div>",
            unsafe_allow_html=True
        )

        st.markdown("### 🚨 Urgency Score")
        st.progress(min(int(urgency), 100))

        if urgency >= 80:
            level_class = "critical"
            level_text = "CRITICAL"
        elif urgency >= 60:
            level_class = "high"
            level_text = "HIGH"
        elif urgency >= 30:
            level_class = "medium"
            level_text = "MEDIUM"
        else:
            level_class = "low"
            level_text = "LOW"

        st.markdown(
            f"<div class='metric-card {level_class}'>Urgency: {urgency}/100 — {level_text}</div>",
            unsafe_allow_html=True
        )

    st.markdown("## 🆘 Emergency Instruction")
    st.success(message)
