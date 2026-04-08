# Reizhuzen

Reizhuzen is a small downloader built on top of `yt-dlp`. It can save video downloads or extract MP3 audio from supported platforms such as YouTube and Instagram.

## Features

- Download video into a `Video/` folder automatically.
- Extract MP3 audio into an `Audio/` folder automatically.
- Control the maximum video quality during download.
- Skip playlists by default unless you explicitly allow them.
- Keep downloads limited to only two folders: `Video/` and `Audio/`.

## Installation

```bash
pip install reizhuzen
```

## CLI Usage

Download a video:

```bash
reizhuzen "https://www.youtube.com/watch?v=your_video_id"
```

Download audio only:

```bash
reizhuzen "https://www.youtube.com/watch?v=your_video_id" --audio
```

Download video with a quality cap:

```bash
reizhuzen "https://www.youtube.com/watch?v=your_video_id" --quality 720
```

Supported `--quality` values:

```text
best, 2160, 1440, 1080, 720, 480, 360
```

Download a playlist:

```bash
reizhuzen "https://www.youtube.com/watch?v=abc123&list=playlist_id" --playlist
```

Show help:

```bash
reizhuzen --help
```

## Python Usage

```python
from reizhuzen import download_video

success = download_video(
    url="https://www.youtube.com/watch?v=your_video_id",
    audio_only=False,
    download_playlist=False,
    video_quality="1080",
)

print("success:", success)
```

## Notes

- `--quality` only affects video downloads.
- Video mode requests the best available stream up to the selected resolution.
- Downloads are always saved into `./Video` or `./Audio`.
- Installing `ffmpeg` is recommended for the best merged video/audio output.
