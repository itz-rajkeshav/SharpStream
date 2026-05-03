import yt_dlp
from yt_dlp.utils import DownloadError


def get_stream_url(video_url: str) -> str:
    if not isinstance(video_url, str) or not video_url.strip():
        raise ValueError("video_url must be a non-empty string")

    ydl_opts = {
        "format": "best[ext=mp4]/best",
        "quiet": True,
        "noplaylist": True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
    except DownloadError as exc:
        raise ValueError(f"Failed to extract stream URL: {exc}") from exc

    direct_url = info.get("url")
    if direct_url:
        return direct_url
    
    # if direct_url is not present then it will check the list of all available stream format from yt-dlp and then return 
    for fmt in info.get("formats") or []:
        fmt_url = fmt.get("url")
        if fmt_url:
            return fmt_url

    raise ValueError("No stream URL found for the provided video")