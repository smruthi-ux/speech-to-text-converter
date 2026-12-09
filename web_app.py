
import streamlit as st
import whisper

st.set_page_config(page_title="Speech to Text Converter")

st.title("Speech to Text Converter")
st.write("Convert your audio into text using Whisper AI.")

@st.cache_resource
def load_model():
    return whisper.load_model("base")

with st.spinner("Loading Whisper AI..."):
    model = load_model()

audio = st.file_uploader(
    "Upload your audio",
    type=["wav", "mp3", "m4a"]
)

if audio is not None:
    if st.button("Convert to Text"):
        with open("uploaded_audio.wav", "wb") as f:
            f.write(audio.getbuffer())

        with st.spinner("Transcribing audio..."):
            result = model.transcribe("uploaded_audio.wav")

        text = result["text"]

        st.subheader("Transcription")
        st.text_area("Your converted text", text, height=200)

        st.download_button(
            "Download Transcription",
            text,
            file_name="transcription.txt"
        )
