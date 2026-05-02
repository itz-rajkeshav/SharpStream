from stream_url import get_stream_url
import os
import subprocess

stream_url = get_stream_url


def capture_frame(stream_url, timestamp):
    os.makedirs("frames",exist_ok=True)

    output_file = f"frames/{int(timestamp)}.jpg"

    command = [
        "ffmpeg",
        "-ss", str(timestamp),
        "-i", stream_url,
        "-frames:v", "1",
        "-q:v", "2",
        "-y",
        output_file
    ]

    subprocess.run(command, check=True)
    return output_file


def prefetch_frames(stream_url, start_time):
    os.makedirs("frames", exist_ok=True)

    command = [
        "ffmpeg",
        "-ss", str(start_time),
        "-i", stream_url,
        "-t", "10",
        "-vf", "fps=1",
        "-q:v", "2",
        "-y",
        "frames/frame_%04d.jpg"
    ]

    subprocess.Popen(command)

