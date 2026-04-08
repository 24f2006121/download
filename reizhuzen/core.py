import os

import yt_dlp


QUALITY_PRESETS = {
    "best": None,
    "2160": 2160,
    "1440": 1440,
    "1080": 1080,
    "720": 720,
    "480": 480,
    "360": 360,
}


def _build_video_format(video_quality):
    max_height = QUALITY_PRESETS[video_quality]
    if max_height is None:
        return "bestvideo*+bestaudio/best"

    return f"bestvideo*[height<={max_height}]+bestaudio/best[height<={max_height}]/best"


def download_video(
    url,
    audio_only=False,
    download_playlist=False,
    video_quality="best",
):
    """
    Download video or audio using yt-dlp.
    """
    if video_quality not in QUALITY_PRESETS:
        raise ValueError(
            f"Unsupported video quality '{video_quality}'. "
            f"Choose from: {', '.join(QUALITY_PRESETS)}"
        )

    folder_name = "Audio" if audio_only else "Video"
    final_output_path = os.path.join(".", folder_name)

    os.makedirs(final_output_path, exist_ok=True)

    ydl_opts = {
        "outtmpl": os.path.join(final_output_path, "%(title)s.%(ext)s"),
        "noplaylist": not download_playlist,
        "ignoreerrors": True,
    }

    if audio_only:
        ydl_opts.update(
            {
                "format": "bestaudio/best",
                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                    }
                ],
            }
        )
    else:
        ydl_opts.update(
            {
                "format": _build_video_format(video_quality),
                "merge_output_format": "mp4",
            }
        )

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starting download for: {url}")
            if not audio_only:
                print(f"Selected video quality: {video_quality}")
            error_code = ydl.download([url])
            return error_code == 0
    except Exception as exc:
        print(f"An error occurred: {exc}")
        return False
