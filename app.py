import streamlit as st
import tempfile
import os
import ffmpeg
from faster_whisper import WhisperModel

# --- UI Layout ---
st.title("Local Audio Transcription (Faster-Whisper, Apple Silicon)")

st.markdown("""
Upload an audio file (mp3, wav, m4a), select model, and transcribe locally using Apple Silicon acceleration.
""")

uploaded_file = st.file_uploader("Upload audio file", type=["mp3", "wav", "m4a"])
model_size = st.selectbox(
    "Model size",
    ["tiny", "base", "small", "medium", "large-v2"],
    index=2
)

if uploaded_file:
    st.audio(uploaded_file)
    start_button = st.button("Start Transcription")
else:
    start_button = False

transcript_area = st.empty()

# --- Helper: Convert to mono 16kHz wav ---
def convert_to_wav(input_bytes, input_ext):
    with tempfile.NamedTemporaryFile(suffix=f".{input_ext}", delete=False) as in_f:
        in_f.write(input_bytes)
        in_f.flush()
        in_path = in_f.name
    out_path = in_path + ".wav"
    (
        ffmpeg.input(in_path)
        .output(out_path, ac=1, ar=16000, format="wav")
        .overwrite_output()
        .run(quiet=True)
    )
    os.remove(in_path)
    return out_path

# --- Transcription logic ---
def transcribe_audio(wav_path, model_size):
    model = WhisperModel(model_size, device="metal", compute_type="int8")
    segments, _ = model.transcribe(wav_path, beam_size=1, language="en", vad_filter=True, vad_parameters=dict(min_silence_duration_ms=500))
    transcript = ""
    for segment in segments:
        transcript += segment.text.strip() + "\n"
        transcript_area.text(transcript)
    return transcript

# --- Main logic ---
if start_button and uploaded_file:
    with st.spinner("Transcribing..."):
        input_ext = uploaded_file.name.split(".")[-1].lower()
        wav_path = convert_to_wav(uploaded_file.read(), input_ext)
        transcript = transcribe_audio(wav_path, model_size)
        # Save transcript next to audio file (in temp dir)
        txt_path = wav_path + ".txt"
        with open(txt_path, "w") as f:
            f.write(transcript)
        st.success("Transcription complete!")
        st.download_button("Download Transcript", transcript, file_name="transcript.txt")
        os.remove(wav_path)
        os.remove(txt_path)
