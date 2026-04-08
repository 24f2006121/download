import sys

import click

from .core import download_video


@click.command()
@click.argument("url")
@click.option("--audio", "-a", is_flag=True, help="Extract audio only (mp3)")
@click.option(
    "--playlist",
    "-p",
    is_flag=True,
    help="Download the entire playlist if the URL contains one",
)
@click.option(
    "--quality",
    "-q",
    default="best",
    type=click.Choice(["best", "2160", "1440", "1080", "720", "480", "360"], case_sensitive=False),
    show_default=True,
    help="Maximum video quality to download",
)
def main(url, audio, playlist, quality):
    """
    Download a video from YouTube, Instagram, and more.
    """
    success = download_video(
        url,
        audio_only=audio,
        download_playlist=playlist,
        video_quality=quality.lower(),
    )
    if success:
        click.secho("Download completed successfully!", fg="green")
    else:
        click.secho("Download failed.", fg="red")
        sys.exit(1)


if __name__ == "__main__":
    main()
