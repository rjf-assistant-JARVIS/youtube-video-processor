# YouTube Video Processor

This project provides a Python-based solution to process YouTube videos, allowing users to extract key information such as video transcripts, key frames, and audio. It's designed to be easy to use and extensible for future enhancements.

## Features

-   Accepts a YouTube video link.
-   Extracts the full transcript of the video.
-   Captures key frames from the video at a specified interval.
-   Extracts the audio from the video into an accessible MP3 format.
-   Organizes all extracted data (transcript, key frames, audio) into a dedicated output directory per video.

## Requirements

Before running the script, ensure you have the following installed:

1.  **Python 3.x**: This project requires Python.
2.  **pip**: Python's package installer, usually comes with Python.
3.  **ffmpeg**: A powerful multimedia framework required for audio extraction.

    *   **On Ubuntu/Debian:**
        ```bash
        sudo apt update
        sudo apt install ffmpeg
        ```
    *   **On macOS (using Homebrew):**
        ```bash
        brew install ffmpeg
        ```
    *   **On Windows:** Download from the [official ffmpeg website](https://ffmpeg.org/download.html) and add it to your system's PATH.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YOUR_GITHUB_USERNAME/youtube-video-processor.git
    cd youtube-video-processor
    ```
    *(Note: The GitHub repository will be created and URL provided after this documentation is complete)*

2.  **Install Python dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the main script:**
    ```bash
    python src/main.py
    ```
2.  The script will prompt you to enter a YouTube video link.
3.  After entering the link, the script will download the video, extract the transcript, capture key frames, and extract the audio.
4.  All processed data will be saved in the `output/VIDEO_ID` directory within the project root, where `VIDEO_ID` is the unique identifier of the YouTube video.

### Example

```bash
python src/main.py
# Enter YouTube video link: https://www.youtube.com/watch?v=your_video_id_here

# Output will be something like:
# Processing YouTube video with ID: your_video_id_here
# Downloading video and audio for https://www.youtube.com/watch?v=your_video_id_here...
# ... (download logs) ...
# Extracting transcript for video ID: your_video_id_here...
# Transcript saved to output/your_video_id_here/your_video_id_here_transcript.txt
# Extracting keyframes from ... at 10-second intervals...
# Extracted X keyframes.
# Extracting audio from ...
# Audio extracted to output/your_video_id_here/your_video_id_here_audio.mp3
#
# --- Processing Complete ---
# All extracted data for video ID 'your_video_id_here' is located in: /path/to/your/project/output/your_video_id_here
# Transcript: output/your_video_id_here/your_video_id_here_transcript.txt
# Keyframes: X files in output/your_video_id_here
# Audio: output/your_video_id_here/your_video_id_here_audio.mp3
```

## Output Structure

For each processed video, a new directory named after its YouTube video ID will be created inside the `output/` folder.

```
youtube-video-processor/
├── output/
│   └── VIDEO_ID_1/
│       ├── VIDEO_ID_1.mp4          # Downloaded video (optional, can be removed after processing)
│       ├── VIDEO_ID_1_transcript.txt # Extracted transcript
│       ├── VIDEO_ID_1_audio.mp3    # Extracted audio
│       ├── keyframe_0000_0s.jpg    # Key frame at 0 seconds
│       ├── keyframe_0001_10s.jpg   # Key frame at 10 seconds
│       └── ...
│   └── VIDEO_ID_2/
│       └── ...
├── src/
│   └── main.py
├── requirements.txt
└── README.md
└── LICENSE
```

## Extensibility

The project is designed with modularity in mind:

-   **`main.py`**: The main script orchestrates the process.
-   **Functions**: Each core functionality (download, transcript, keyframes, audio) is encapsulated in its own function, making it easy to modify or replace specific components.
-   **Configuration**: Future versions could introduce a configuration file (e.g., `config.ini` or `config.json`) to allow users to customize keyframe intervals, output formats, and other parameters without modifying the code.
-   **Error Handling**: Basic error handling is in place, but can be expanded for more specific error types and user feedback.

Potential future enhancements include:
-   Command-line arguments for non-interactive usage.
-   Support for batch processing of multiple YouTube links.
-   More advanced keyframe detection algorithms (e.g., based on scene changes).
-   Integration with other transcription services.

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.
