# Faster-Whisper Local Transcription App

A 100% local audio transcription app optimized for Apple Silicon (M1/M2/M3).

## Features
- Fully local execution (no API or external server required)
- Upload mp3, wav, or m4a files for transcription
- Fast inference using Apple Silicon Metal + int8
- Model selection: tiny, base, small, medium, large-v2
- Automatic conversion to 16kHz mono wav with ffmpeg
- Live transcription display in browser and .txt export

## Usage

1. **Create and activate a virtual environment**
    ```sh
    python3 -m venv .venv
    source .venv/bin/activate
    ```
2. **Install dependencies**
    ```sh
    pip install -r requirements.txt
    ```
3. **Install ffmpeg (if not already installed)**
    ```sh
    brew install ffmpeg
    ```
4. **Start the app**
    ```sh
    .venv/bin/streamlit run app.py
    ```
5. **Open in your browser**
    - http://localhost:8501

## Notes
- The model will be downloaded automatically on first use (requires internet connection).
- All conversion and inference is performed locally.
- Large models or long audio files may require significant memory and time.

## License
MIT
