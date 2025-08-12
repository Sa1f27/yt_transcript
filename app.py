import os
import json
import subprocess
from groq import Groq
from dotenv import load_dotenv
from pydub import AudioSegment

load_dotenv()

def transcribe_audio_chunk(client, audio_chunk_path, language_code):
    """Sends a single audio chunk to Groq for transcription in a specific language."""
    with open(audio_chunk_path, "rb") as file_handle:
        transcription = client.audio.transcriptions.create(
            file=(os.path.basename(audio_chunk_path), file_handle.read()),
            model="whisper-large-v3-turbo",
            language=language_code  # Specify the language here
        )
    return transcription.text

def get_youtube_transcript_with_yt_dlp(url: str, language_code: str, chunk_duration_minutes: int = 10) -> None:
    """
    Downloads and transcribes a YouTube video in a specified language.
    """
    if not os.getenv("GROQ_API_KEY"):
        print("❌ Error: GROQ_API_KEY environment variable not found.")
        return
        
    client = Groq()
    temp_audio_file = "temp_downloaded_audio"
    final_audio_file = None

    try:
        # 1. Download Full YouTube Audio using yt-dlp 📥
        print(f"Downloading full audio from YouTube using yt-dlp...")
        command = [
            "yt-dlp", "-f", "bestaudio", "-o", f"{temp_audio_file}.%(ext)s", url
        ]
        subprocess.run(command, check=True, capture_output=True, text=True)

        possible_extensions = ['.m4a', '.webm', '.ogg', '.mp3']
        for ext in possible_extensions:
            if os.path.exists(temp_audio_file + ext):
                final_audio_file = temp_audio_file + ext
                break

        if not final_audio_file:
            print("❌ Error: Could not find the downloaded audio file.")
            return

        print(f"✅ Full audio downloaded: {final_audio_file}")

        # 2. Split Audio into Chunks ✂️
        print("Splitting audio into chunks...")
        sound = AudioSegment.from_file(final_audio_file)
        chunk_length_ms = chunk_duration_minutes * 60 * 1000
        chunks = [sound[i:i + chunk_length_ms] for i in range(0, len(sound), chunk_length_ms)]
        
        num_chunks = len(chunks)
        print(f"✅ Audio split into {num_chunks} chunk(s).")
        
        full_transcript = []
        
        # 3. Transcribe Each Chunk 🎤
        for i, chunk in enumerate(chunks):
            chunk_filename = f"temp_chunk_{i}.mp3"
            print(f"Processing chunk {i + 1}/{num_chunks}...")
            chunk.export(chunk_filename, format="mp3")
            
            # Pass the language code to the transcription function
            transcript_part = transcribe_audio_chunk(client, chunk_filename, language_code)
            full_transcript.append(transcript_part)
            
            os.remove(chunk_filename)
            print(f"✅ Chunk {i + 1} transcribed.")
            
        final_transcript = " ".join(full_transcript)
        
        # 4. Save Final Transcript 📝
        transcript_filename = "youtube_transcript.txt"
        with open(transcript_filename, "w", encoding="utf-8") as f:
            f.write(final_transcript)
        print(f"📝 Full transcript saved to: {transcript_filename}")

    except subprocess.CalledProcessError as e:
        print(f"❌ yt-dlp Error: Failed to download the video.\n   Error details: {e.stderr}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
    finally:
        # 5. Clean up all temporary audio files 🧹
        if final_audio_file and os.path.exists(final_audio_file):
            os.remove(final_audio_file)
            print(f"🧹 Cleaned up main audio file: {final_audio_file}")

# --- Main execution block ---
if __name__ == "__main__":
    video_url = input("Enter the YouTube video URL: ")
    # Ask the user for the language code
    lang_code = input("Enter the 2-letter language code (e.g., en, ur, hi, es): ").lower()
    
    if video_url and lang_code:
        get_youtube_transcript_with_yt_dlp(video_url, lang_code)
    else:
        print("URL or language code was not provided. Exiting.")