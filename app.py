import io
import time
import numpy as np
import streamlit as st
import wave

# -----------------------------
# Helpers
# -----------------------------

def _make_sine_wav(seconds: float = 1.0, sr: int = 16000, freq: float = 440.0):
    """Return bytes of a simple sine wave WAV file (placeholder audio)."""
    t = np.linspace(0, seconds, int(sr * seconds), endpoint=False)
    audio = (0.2 * np.sin(2 * np.pi * freq * t)).astype(np.float32)

    # Write WAV
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16-bit PCM
        wf.setframerate(sr)
        # convert float32 to int16
        int_audio = (audio * 32767).astype(np.int16)
        wf.writeframes(int_audio.tobytes())
    buf.seek(0)
    return buf


def _fake_latency(label: str = "Processing", secs: float = 1.0):
    with st.spinner(f"{label}…"):
        time.sleep(secs)


# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Murf Voice Studio – Wireframe",
    page_icon="🎙️",
    layout="wide",
)

# -----------------------------
# Header / Navbar
# -----------------------------
st.markdown(
    """
    <style>
        .mini-nav {display:flex; gap: 1rem; align-items:center;}
        .mini-nav a {text-decoration:none; font-weight:600; opacity:0.8}
        .mini-nav a:hover {opacity:1}
    </style>
    """,
    unsafe_allow_html=True,
)

col_logo, col_nav = st.columns([1, 3])
with col_logo:
    st.write("### 🎙️ Murf Voice Studio (Wireframe)")
with col_nav:
    st.markdown(
        """
        <div class="mini-nav">
            <a href="#home">Home</a>
            <a href="#features">Features</a>
            <a href="#try-demo">Try Demo</a>
            <a href="#docs">Docs</a>
            <a href="#about">About</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()

# -----------------------------
# Hero Section
# -----------------------------
left, right = st.columns([1.2, 1])
with left:
    st.markdown("## Bring voices to life with AI")
    st.write(
        "Use Murf TTS, Dubbing, and Streaming APIs to build real-time, emotion-aware voice experiences."
    )
    c1, c2 = st.columns(2)
    with c1:
        st.button("🚀 Try Demo Now", type="primary")
    with c2:
        st.button("⭐ View GitHub")
with right:
    st.info("(Hero Graphic Placeholder: waveform / microphone art)")

st.divider()

# -----------------------------
# Sidebar – Controls
# -----------------------------
st.sidebar.header("Configuration")
voices = [
    "en-US-natalie",
    "en-IN-rahul",
    "en-GB-oliver",
    "ja-JP-sayaka",
    "hi-IN-aarti",
]
emotions = ["Neutral", "Happy", "Sad", "Angry", "Excited", "Calm"]
languages = ["English (US)", "English (IN)", "Japanese", "Hindi"]

voice = st.sidebar.selectbox("Voice", voices, index=0)
emotion = st.sidebar.selectbox("Emotion", emotions, index=0)
language = st.sidebar.selectbox("Language", languages, index=0)
speed = st.sidebar.slider("Speed", 0.5, 2.0, 1.0, 0.05)
pitch = st.sidebar.slider("Pitch", -12, 12, 0, 1)

st.sidebar.caption("Advanced options are placeholders for Murf params.")

# -----------------------------
# Input Section (Voice/Text)
# -----------------------------
st.markdown("### 🎚️ Input & Processing")

inp_left, inp_right = st.columns([1, 1])
with inp_left:
    st.write("#### Input")
    st.write("Upload audio, record, or type text.")

    uploaded = st.file_uploader("Upload audio/video (wav/mp3/mkv)", type=["wav", "mp3", "m4a", "mp4", "mkv"]) 
    text_input = st.text_area("Or enter text for TTS", placeholder="Type something to synthesize…")

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        record_clicked = st.button("🎙️ Record (placeholder)")
    with col_b:
        transcribe_clicked = st.button("🔄 Convert / Transcribe")
    with col_c:
        preview_clicked = st.button("🎧 Preview")

with inp_right:
    st.write("#### Processing Options")
    st.write("Select voice, emotion, language, and tune speed/pitch from the sidebar.")
    st.success("This is a non-functional UI wireframe. Hook these controls to Murf APIs.")

st.divider()

# -----------------------------
# Output Tabs
# -----------------------------
text_tab, audio_tab, video_tab = st.tabs(["📝 Text", "🔊 Audio", "🎬 Video Preview"]) 

if "wf_text" not in st.session_state:
    st.session_state.wf_text = ""
if "wf_audio" not in st.session_state:
    st.session_state.wf_audio = None

# Simulate actions
if transcribe_clicked:
    _fake_latency("Transcribing / Synthesizing", 1.2)
    # In a real app: call Murf STT or TTS, set outputs
    st.session_state.wf_text = (
        text_input.strip() or "(Transcribed text will appear here)"
    )
    st.session_state.wf_audio = _make_sine_wav(seconds=1.5, freq=523.25)

if preview_clicked:
    _fake_latency("Generating Preview", 0.8)
    if st.session_state.get("wf_audio") is None:
        st.session_state.wf_audio = _make_sine_wav(seconds=1.0)

with text_tab:
    st.subheader("Output Text")
    if st.session_state.wf_text:
        st.write(st.session_state.wf_text)
    else:
        st.info("Transcribed/translated text will show up here.")

with audio_tab:
    st.subheader("Audio Player")
    if st.session_state.wf_audio is not None:
        st.audio(st.session_state.wf_audio.read(), format="audio/wav")
        st.caption("(Placeholder audio – replace with Murf TTS output)")
        st.session_state.wf_audio.seek(0)
    else:
        st.warning("No audio yet. Click Convert/Preview to generate placeholder audio.")

with video_tab:
    st.subheader("Video Dubbing Preview")
    st.info("(Video preview area – show dubbed clip here when implemented)")

st.divider()

# -----------------------------
# Showcase Cards (Examples)
# -----------------------------
st.markdown("### 🧪 Project Showcase")
sc1, sc2, sc3 = st.columns(3)
with sc1:
    st.write("#### TTS + Emotion Control")
    st.caption("Synthesize text with selected voice & emotion.")
    st.button("Demo 1 (placeholder)")
with sc2:
    st.write("#### Dubbing Assistant")
    st.caption("Apply TTS to a source clip and mix back the audio.")
    st.button("Demo 2 (placeholder)")
with sc3:
    st.write("#### Streaming Voice Agent")
    st.caption("Websocket low-latency speech backchannel.")
    st.button("Demo 3 (placeholder)")

st.divider()

# -----------------------------
# Footer
# -----------------------------
st.caption("Built with ❤️ using Murf APIs – Hackathon Wireframe UI. Replace placeholders with real API calls.")
