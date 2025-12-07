# Audio Clean & Trim

This tool automates the process of extracting audio from video files, removing background noise, and splitting the audio into individual chunks based on silence. It is designed to help organize audio samples from video recordings (e.g., alphabet recitations).

## Features

*   **Automatic Organization**: Creates a dedicated folder for each video in the `output` directory.
*   **Audio Extraction**: Extracts high-quality audio from video files (MP4, MOV, AVI, MKV).
*   **Noise Reduction**: Applies background noise reduction to clean up the audio.
*   **Smart Splitting**: Splits the audio track into individual files based on silence detection.
*   **Idempotency**: Skips files that have already been processed to save time.

## Setup

1.  **Clone the repository** (or download the files).

2.  **Set up a Python virtual environment** (recommended):
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

    *Note: This project uses `moviepy`, `pydub`, `noisereduce`, `librosa`, and `soundfile`.*

## Usage

1.  **Prepare Input**: Place your video files (e.g., `.mp4`) into the `input/` folder.

2.  **Run the Script**:
    ```bash
    python process_audio.py
    ```

3.  **Check Output**: The processed files will be generated in the `output/` folder.
    *   Each video gets its own subfolder.
    *   Inside, you will find:
        *   The original video file.
        *   `extracted_audio.wav`: The raw extracted audio.
        *   `clean_audio.wav`: The audio after noise reduction.
        *   `VideoName - 1.wav`, `VideoName - 2.wav`, etc.: The individual audio chunks.

## Configuration

You can adjust the silence detection parameters in `process_audio.py` if the splitting is too sensitive or not sensitive enough:

```python
chunks = split_on_silence(
    audio,
    min_silence_len=500, # Minimum length of silence to be considered a split (in ms)
    silence_thresh=-40,  # Silence threshold in dB
    keep_silence=200     # Amount of silence to leave at the beginning/end of chunks (in ms)
)
```
