"""Gets captions from a YouTube video."""
import re
from urllib.parse import parse_qs, urlparse

from youtube_transcript_api import (NoTranscriptFound, TranscriptsDisabled,
                                    VideoUnavailable, YouTubeTranscriptApi)


def extract_video_id(url):
    """Return the 11-character video ID, or None if the URL is invalid."""
    url = url.strip()
    if "://" not in url:
        url = "https://" + url
    parts = urlparse(url)
    host = (parts.hostname or "").removeprefix("www.").removeprefix("m.")
    video_id = ""
    if host == "youtu.be":
        video_id = parts.path.strip("/")
    elif host in ("youtube.com", "music.youtube.com"):
        if parts.path == "/watch":
            video_id = parse_qs(parts.query).get("v", [""])[0]
        elif parts.path.startswith(("/shorts/", "/embed/", "/live/")):
            video_id = parts.path.split("/")[2]
    return video_id if re.fullmatch(r"[\w-]{11}", video_id) else None


def get_transcript(url):
    """Return the caption text. Raises ValueError with a friendly message."""
    video_id = extract_video_id(url)
    if not video_id:
        raise ValueError("That is not a valid YouTube video URL.")
    try:
        available = list(YouTubeTranscriptApi().list(video_id))
        if not available:
            raise ValueError("This video has no captions.")
        # Prefer English or Hindi, otherwise take the first language
        chosen = next((t for code in ("en", "en-IN", "hi") for t in available
                       if t.language_code == code), available[0])
        return " ".join(snippet.text for snippet in chosen.fetch())
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("Captions are not available for this video.")
    except VideoUnavailable:
        raise ValueError("This video is unavailable or private.")
    except ValueError:
        raise
    except Exception:
        raise ValueError("Could not fetch captions. Check your internet; YouTube "
                         "may also be blocking requests from your network.")
