import streamlit as st
from utils.text_emotion import TextEmotion
from utils.audio_emotion import AudioEmotion
from utils.response_gen import ResponseGen
import tempfile
from gtts import gTTS

# ----------------------------------------------------
# PAGE SETUP
# ----------------------------------------------------
st.set_page_config(page_title="Emotion-Aware AI Companion", layout="centered")
st.title("🧠 Emotion-Aware AI Companion")

# ----------------------------------------------------
# LOAD MODELS (cached)
# ----------------------------------------------------
@st.cache_resource
def load_text_model():
    return TextEmotion()

@st.cache_resource
def load_audio_model():
    return AudioEmotion()

@st.cache_resource
def load_response_model():
    return ResponseGen()

text_model = load_text_model()
audio_model = load_audio_model()
response_model = load_response_model()

# ----------------------------------------------------
# SIDEBAR INPUT MODE
# ----------------------------------------------------
st.sidebar.header("Input Mode")
mode = st.sidebar.selectbox("Choose input", ["Text", "Voice"])

# ----------------------------------------------------
# TEXT MODE
# ----------------------------------------------------
if mode == "Text":
    st.subheader("💬 Text Emotion Analyzer")

    user_text = st.text_area("Tell me how you feel:", height=150)

    analyze_text = st.button("Analyze Emotion")

    if analyze_text:
        if not user_text.strip():
            st.error("Please enter some text.")
        else:
            # Predict emotion
            result = text_model.predict(user_text)
            emotion = result.get("label", "neutral")

            st.write("### 🎭 Detected Emotion:", f"**{emotion}**")

            # Generate reply
            reply = response_model.generate(emotion, context=user_text)
            st.success(reply)

            # Text-to-Speech
            speak_btn = st.button("🔊 Speak Reply")

            if speak_btn:
                try:
                    tts = gTTS(reply)
                    tf = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                    tts.save(tf.name)
                    st.audio(tf.name)
                except Exception as e:
                    st.error(f"Failed to generate speech: {e}")

# ----------------------------------------------------
# VOICE MODE
# ----------------------------------------------------
elif mode == "Voice":
    st.subheader("🎤 Voice Emotion Analyzer")

    uploaded = st.file_uploader("Upload an audio file (WAV or MP3)", type=["wav", "mp3"])

    if uploaded:
        # Save file to a temporary location
        suffix = "." + uploaded.name.split(".")[-1].lower()
        tf = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
        tf.write(uploaded.getvalue())
        tf.flush()

        st.audio(tf.name)

        analyze_audio = st.button("Analyze Audio")

        if analyze_audio:
            try:
                result = audio_model.predict_from_file(tf.name)
                emotion = result.get("label", "neutral")

                st.write("### 🎭 Detected Emotion:", f"**{emotion}**")

                reply = response_model.generate(emotion)
                st.success(reply)

            except Exception as e:
                st.error(f"Audio analysis failed: {e}")

# ----------------------------------------------------
# FOOTER
# ----------------------------------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit, Hugging Face, and PyTorch")
