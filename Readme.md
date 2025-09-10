# HuggingFace Whisper Audio Transcriber

This Python script utilizes HuggingFace's Inference Client with the Whisper model to transcribe audio files and save the output in various formats (JSON, SRT, VTT, TXT).

## Features

*   Transcribes audio files using `openai/whisper-large-v3` model via HuggingFace.
*   Supports saving transcripts in JSON, SRT, VTT, and plain text (TXT) formats.
*   Allows saving to all supported formats simultaneously.
*   Generates timestamped output for SRT and VTT formats.

## Prerequisites

Before running the script, ensure you have:

*   Python 3.x installed.
*   A HuggingFace API key. You can obtain one from the [HuggingFace website](https://huggingface.co/settings/tokens).

## Installation

1.  **Clone the repository (if applicable) or save the script:**
    ```bash
    git clone https://github.com/ADEL-MAHMOUD10/huggingface_whisper-model.git

    cd huggingface_whisper-model
    ```
    Otherwise, just save the [main.py](main.py) file to your local machine.

2.  **Install the required Python library:**
    ```bash
    pip install huggingface_hub
    ```

## Configuration

Open the [main.py](main.py) file and replace `' '` with your actual HuggingFace API key:

```python
# filepath: d:\VSCODE\huggin_whisper\main.py
# ...existing code...
client = InferenceClient(
    provider="fal-ai",
    api_key='YOUR_HUGGINGFACE_API_KEY_HERE',  # Put your HuggingFace API key here
)
# ...existing code...
```

## Usage

1.  **Run the script:**
    ```bash
    python main.py
    ```

2.  **Enter the audio filename** when prompted (e.g., `audio.mp3`). Ensure the audio file is in the same directory as the script or provide its full path.

3.  **Choose the desired output format** (1 for JSON, 2 for SRT, 3 for VTT, 4 for TXT, or 5 for all formats).

The script will then transcribe the audio and save the output files with a timestamped base name (e.g., `output_YYYYMMDD_HHMMSS.json`).

### Example Interaction

```
Enter audio filename (e.g., audio.mp3): my_audio.mp3
🎙️ Transcribing... please wait
Choose output format (1.json, 2.srt, 3.vtt, 4.txt, 5.all): 5
✅ Saved transcript to output_20231027_103000.json
✅ Saved transcript to output_20231027_103000.srt
✅ Saved transcript to output_20231027_103000.vtt
✅ Saved transcript to output_20231027_103000.txt
```

## Important Note

HuggingFace's free plan for the Inference Client typically supports **only very short audio files** for transcription. For longer audio files, you might need to consider a paid plan or alternative methods.