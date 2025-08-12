# YouTube Video Transcriber using Groq API

This command-line tool downloads audio from a YouTube video, transcribes it into text using Groq's fast Whisper API, and saves the complete transcript to a file. It's designed to handle long videos efficiently by processing them in chunks and supports transcription in multiple languages.

## Features

- **YouTube Audio Download**: Uses `yt-dlp` to fetch the best available audio from any YouTube video.
- **High-Speed Transcription**: Leverages the Groq API and Whisper-large-v3 for fast and accurate transcription.
- **Multi-Language Support**: Allows users to specify the language of the audio for more accurate results.
- **Handles Long Videos**: Automatically splits audio into smaller chunks to meet API limits and ensure reliability.
- **Simple CLI**: Easy-to-use interactive command-line interface.
- **Automatic Cleanup**: Deletes temporary audio files after the transcription is complete.

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python 3.7+**
- **FFmpeg**: `pydub` requires FFmpeg for audio processing. You can download it from the official FFmpeg website and ensure it's in your system's PATH.
- **yt-dlp**: The script calls `yt-dlp` as a command-line tool. Install it by following the instructions on the official yt-dlp repository.

## Setup and Installation

1.  **Clone the repository:**

    ```sh
    git clone https://github.com/Sa1f27/yt_transcript.git
    cd yt-transcript
    ```

2.  **Create a virtual environment (recommended):**

    ```sh
    python -m venv venv
    venv/scripts/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required Python packages:**
    A `requirements.txt` file is useful for this. Create one with the content below and run `pip install -r requirements.txt`.

4.  **Set up your environment variables:**
    - Create a file named `.env` in the root of the project directory.
    - Add your Groq API key to the `.env` file:
      ```
      GROQ_API_KEY="YOUR_GROQ_API_KEY_HERE"
      ```
    - You can get an API key from the Groq Console.

## `requirements.txt`

```
groq
python-dotenv
pydub
```

## Usage

Run the script from your terminal:

```sh
python app.py
```

The script will prompt you to enter:

1.  The YouTube video URL.
2.  The 2-letter language code for the transcription (e.g., `en` for English, `ur` for Urdu, `es` for Spanish).

The script will then download, process, and transcribe the video. The final transcript will be saved in a file named `youtube_transcript.txt` in the project directory.
