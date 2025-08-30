import streamlit as st
from transformers import pipeline
import tempfile
import os
import base64

# Load Hugging Face TTS pipeline (e.g., espnet model)
tts = pipeline("text-to-speech", model="facebook/mms-tts-eng")  

st.title("EchoVerse - AI Powered Audiobook Tool 🎧")
st.write("Convert your text into expressive audio narration")

# Text input
text = st.text_area("Enter text to convert:", "Hello! Welcome to EchoVerse, your audiobook assistant.")

# Generate speech
if st.button("Convert to Speech"):
    with st.spinner("Generating speech..."):
        # Run TTS
        speech = tts(text)

        # Save as temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
            f.write(speech["audio"])
            temp_path = f.name

        # Read file for download + playback
        with open(temp_path, "rb") as f:
            audio_bytes = f.read()

        # Audio player
        st.audio(audio_bytes, format="audio/wav")

        # Download link
        b64 = base64.b64encode(audio_bytes).decode()
        href = f'<a href="data:audio/wav;base64,{b64}" download="output.wav">Download Audio</a>'
        st.markdown(href, unsafe_allow_html=True)

        # Cleanup
        os.remove(temp_path)