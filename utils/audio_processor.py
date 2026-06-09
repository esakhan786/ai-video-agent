import os

FFMPEG_PATH = r"E:\Downloads\ffmpeg-8.1.1-essentials_build\ffmpeg-8.1.1-essentials_build\bin"

# VERY IMPORTANT: make ffmpeg/ffprobe visible to Python, pydub, yt_dlp
os.environ["PATH"] = FFMPEG_PATH + os.pathsep + os.environ["PATH"]

import yt_dlp
from pydub import AudioSegment

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

AudioSegment.converter = os.path.join(FFMPEG_PATH, "ffmpeg.exe")


def download_youtube_audio(url: str) -> str:
    output_template = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_template,
        "ffmpeg_location": FFMPEG_PATH,
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        downloaded = ydl.prepare_filename(info)

    wav_path = os.path.splitext(downloaded)[0] + ".wav"

    if not os.path.exists(wav_path):
        raise FileNotFoundError(f"WAV file not created: {wav_path}")

    return wav_path


def convert_to_wav(input_path: str) -> str:
    input_path = input_path.strip().strip('"')

    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(DOWNLOAD_DIR, f"{name}_converted.wav")

    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000)
    audio.export(output_path, format="wav")

    return output_path


def chunk_audio(wav_path: str, chunk_minutes: int = 10) -> list:
    if not os.path.exists(wav_path):
        raise FileNotFoundError(f"WAV file not found: {wav_path}")

    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000
    chunks = []

    for i, start in enumerate(range(0, len(audio), chunk_ms)):
        chunk = audio[start:start + chunk_ms]
        chunk_path = os.path.join(
            DOWNLOAD_DIR,
            f"{os.path.splitext(os.path.basename(wav_path))[0]}_chunk_{i}.wav"
        )
        chunk.export(chunk_path, format="wav")
        chunks.append(chunk_path)

    return chunks


def process_input(source: str) -> list:
    source = source.strip().strip('"')

    if source.startswith("http://") or source.startswith("https://"):
        wav_path = download_youtube_audio(source)
    else:
        wav_path = convert_to_wav(source)

    return chunk_audio(wav_path)


if __name__ == "__main__":
    source = input("Enter YouTube URL or local file path: ")
    chunks = process_input(source)
    for chunk in chunks:
        print(chunk)