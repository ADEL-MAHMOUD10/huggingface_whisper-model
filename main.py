"""
 NOTE: This script uses HuggingFace , For free plan supports
    ONLY very short audio files for transcription.
===============================================================
    Transcribe audio files using HuggingFace's Whisper model and save
    the output in various formats (JSON, SRT, VTT, TXT).
"""

import os
import json
from huggingface_hub import InferenceClient
from datetime import datetime

# HuggingFace Inference Client
client = InferenceClient(
    provider="fal-ai",
    api_key='',  # Put your HuggingFace API key here
)

def format_timestamp(seconds: float) -> str:
    """Format seconds into SRT/VTT timestamp."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds_int = int(seconds % 60)
    milliseconds = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{seconds_int:02},{milliseconds:03}"

def save_json(transcript, filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(transcript, f, indent=4, ensure_ascii=False)
    print(f"✅ Saved transcript to {filename}")

def save_srt(transcript, filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        for i, item in enumerate(transcript.get("chunks", [])):
            start_time = format_timestamp(item["timestamp"][0])
            end_time = format_timestamp(item["timestamp"][1])
            text = item["text"]
            f.write(f"{i+1}\n")
            f.write(f"{start_time} --> {end_time}\n")
            f.write(f"{text}\n\n")
    print(f"✅ Saved transcript to {filename}")

def save_vtt(transcript, filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for item in transcript.get("chunks", []):
            start_time = format_timestamp(item["timestamp"][0]).replace(",", ".")
            end_time = format_timestamp(item["timestamp"][1]).replace(",", ".")
            text = item["text"]
            f.write(f"{start_time} --> {end_time}\n")
            f.write(f"{text}\n\n")
    print(f"✅ Saved transcript to {filename}")

def save_txt(transcript, filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        for item in transcript.get("chunks", []):
            f.write(f"{item['text']}\n")
    print(f"✅ Saved transcript to {filename}")

def save_all(transcript, base_name: str):
    """Save transcript in all formats."""
    save_json(transcript, f"{base_name}.json")
    save_srt(transcript, f"{base_name}.srt")
    save_vtt(transcript, f"{base_name}.vtt")
    save_txt(transcript, f"{base_name}.txt")

def main():
    # Ask user for audio file
    audio_file = input("Enter audio filename (e.g., audio.mp3): ").strip()
    if not os.path.exists(audio_file):
        print("❌ File not found!")
        return

    # Output filenames base
    time_now = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_name = f"output_{time_now}"

    # Transcription process
    try:
        print("🎙️ Transcribing... please wait")
        transcript = client.automatic_speech_recognition(
            audio_file,
            model="openai/whisper-large-v3"
        )
    except Exception as e:
        print("❌ Error during transcription:", e)
        return

    # Ask for output format
    user_choice = input("Choose output format (1.json, 2.srt, 3.vtt, 4.txt, 5.all): ").strip().lower()

    if user_choice in ("1", "json"):
        save_json(transcript, f"{base_name}.json")
    elif user_choice in ("2", "srt"):
        save_srt(transcript, f"{base_name}.srt")
    elif user_choice in ("3", "vtt"):
        save_vtt(transcript, f"{base_name}.vtt")
    elif user_choice in ("4", "txt"):
        save_txt(transcript, f"{base_name}.txt")
    elif user_choice in ("5", "all"):
        save_all(transcript, base_name)
    else:
        print("❌ Invalid choice. Please choose '1', '2', '3', '4', or '5'.")

if __name__ == "__main__":
    main()
