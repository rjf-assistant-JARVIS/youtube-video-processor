import os
import re
import subprocess
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter
import cv2
from PIL import Image

def sanitize_filename(title):
    # Remove characters that are not allowed in filenames
    sanitized_title = re.sub(r'[\\/:*?"<>|]', '', title)
    # Replace spaces with underscores
    sanitized_title = sanitized_title.replace(' ', '_')
    return sanitized_title

def download_youtube_video(youtube_url, output_path, video_id):
    print(f"Downloading video and audio for {youtube_url}...")
    try:
        # Download video and audio
        command = [
            'yt-dlp',
            '-f', 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            '--merge-output-format', 'mp4',
            '-o', os.path.join(output_path, f'{video_id}.%(ext)s'),
            youtube_url
        ]
        subprocess.run(command, check=True)

        # Find the downloaded video file
        downloaded_files = [f for f in os.listdir(output_path) if f.startswith(video_id) and f.endswith('.mp4')]
        if downloaded_files:
            return os.path.join(output_path, downloaded_files[0])
        else:
            print("Error: Could not find the downloaded video file.")
            return None
    except subprocess.CalledProcessError as e:
        print(f"Error downloading video: {e}")
        return None

def extract_transcript(video_id, output_path):
    print(f"Extracting transcript for video ID: {video_id}...")
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        transcript = transcript_list.find_generated(language_codes=['en'])
        formatted_transcript = transcript.fetch()

        formatter = TextFormatter()
        text_formatted = formatter.format_transcript(formatted_transcript)

        transcript_file = os.path.join(output_path, f'{video_id}_transcript.txt')
        with open(transcript_file, 'w', encoding='utf-8') as f:
            f.write(text_formatted)
        print(f"Transcript saved to {transcript_file}")
        return transcript_file
    except Exception as e:
        print(f"Error extracting transcript: {e}")
        return None

def extract_keyframes(video_path, output_path, interval_seconds=10):
    print(f"Extracting keyframes from {video_path} at {interval_seconds}-second intervals...")
    try:
        vidcap = cv2.VideoCapture(video_path)
        fps = vidcap.get(cv2.CAP_PROP_FPS)
        total_frames = int(vidcap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps
        print(f"Video FPS: {fps}, Total Frames: {total_frames}, Duration: {duration:.2f} seconds")

        count = 0
        success = True
        keyframe_files = []

        while success:
            # Set the current frame position
            frame_id = int(fps * interval_seconds * count)
            if frame_id >= total_frames:
                break
            vidcap.set(cv2.CAP_PROP_POS_FRAMES, frame_id)
            success, image = vidcap.read()

            if success:
                timestamp_sec = frame_id / fps
                keyframe_filename = os.path.join(output_path, f'keyframe_{count:04d}_{int(timestamp_sec)}s.jpg')
                cv2.imwrite(keyframe_filename, image)
                keyframe_files.append(keyframe_filename)
                count += 1
            else:
                break

        vidcap.release()
        print(f"Extracted {len(keyframe_files)} keyframes.")
        return keyframe_files
    except Exception as e:
        print(f"Error extracting keyframes: {e}")
        return None

def extract_audio(video_path, output_path, video_id):
    print(f"Extracting audio from {video_path}...")
    audio_file = os.path.join(output_path, f'{video_id}_audio.mp3')
    try:
        # Use ffmpeg to extract audio as mp3
        command = [
            'ffmpeg',
            '-i', video_path,
            '-vn',  # no video
            '-acodec', 'libmp3lame', # audio codec
            '-q:a', '2',  # variable bitrate quality (2 is good)
            audio_file
        ]
        subprocess.run(command, check=True, stderr=subprocess.PIPE)
        print(f"Audio extracted to {audio_file}")
        return audio_file
    except subprocess.CalledProcessError as e:
        print(f"Error extracting audio: {e.stderr.decode()}")
        return None
    except FileNotFoundError:
        print("ffmpeg not found. Please install ffmpeg to extract audio.")
        return None

def process_youtube_video(youtube_url):
    video_id_match = re.search(r'(?<=v=)[^&]+', youtube_url)
    if not video_id_match:
        video_id_match = re.search(r'(?<=youtu.be/)[^?]+', youtube_url)

    if not video_id_match:
        print("Could not extract video ID from the URL.")
        return

    video_id = video_id_match.group(0)
    print(f"Processing YouTube video with ID: {video_id}")

    output_dir = os.path.join('output', video_id)
    os.makedirs(output_dir, exist_ok=True)

    # 1. Download video and audio
    downloaded_video_path = download_youtube_video(youtube_url, output_dir, video_id)

    # 2. Extract transcript
    transcript_file = extract_transcript(video_id, output_dir)

    # 3. Capture key frames
    keyframe_files = None
    if downloaded_video_path:
        keyframe_files = extract_keyframes(downloaded_video_path, output_dir)
    else:
        print("Skipping keyframe extraction: video download failed.")

    # 4. Extract audio
    audio_file = None
    if downloaded_video_path:
        audio_file = extract_audio(downloaded_video_path, output_dir, video_id)
    else:
        print("Skipping audio extraction: video download failed.")

    print("\n--- Processing Complete ---")
    print(f"All extracted data for video ID '{video_id}' is located in: {os.path.join(os.getcwd(), output_dir)}")
    print(f"Transcript: {transcript_file if transcript_file else 'N/A'}")
    print(f"Keyframes: {len(keyframe_files) if keyframe_files else 0} files in {output_dir}")
    print(f"Audio: {audio_file if audio_file else 'N/A'}")

    # Optionally, remove the downloaded video to save space if only audio/keyframes are needed long term
    # if downloaded_video_path and os.path.exists(downloaded_video_path):
    #     os.remove(downloaded_video_path)
    #     print(f"Removed original downloaded video: {downloaded_video_path}")


if __name__ == "__main__":
    # Example usage:
    # video_link = "https://www.youtube.com/watch?v=dQw4w9WgXcQ" # Rick Astley
    video_link = input("Enter YouTube video link: ")
    process_youtube_video(video_link)
