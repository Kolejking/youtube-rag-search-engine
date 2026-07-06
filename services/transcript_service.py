"""
Service responsible for handling YouTube transcript operations.
"""

from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import YouTubeTranscriptApi


class TranscriptService:
    """
    Service for extracting information from YouTube URLs.
    """

    @staticmethod
    def extract_video_id(url: str) -> str:
        """
        Extract the YouTube video ID from different URL formats.

        Supported formats:
        - https://www.youtube.com/watch?v=VIDEO_ID
        - https://youtu.be/VIDEO_ID
        - https://www.youtube.com/shorts/VIDEO_ID
        - https://www.youtube.com/embed/VIDEO_ID

        Args:
            url: YouTube video URL.

        Returns:
            Extracted YouTube video ID.

        Raises:
            ValueError: If the URL format is not supported.
        """

        parsed_url = urlparse(url)

        # https://www.youtube.com/watch?v=VIDEO_ID
        if "youtube.com" in parsed_url.netloc:

            if parsed_url.path == "/watch":
                query = parse_qs(parsed_url.query)

                if "v" in query:
                    return query["v"][0]

            # https://www.youtube.com/shorts/VIDEO_ID
            if parsed_url.path.startswith("/shorts/"):
                return parsed_url.path.split("/")[2]

            # https://www.youtube.com/embed/VIDEO_ID
            if parsed_url.path.startswith("/embed/"):
                return parsed_url.path.split("/")[2]

        # https://youtu.be/VIDEO_ID
        if "youtu.be" in parsed_url.netloc:
            return parsed_url.path.lstrip("/")

        raise ValueError("Unsupported YouTube URL.")

    @staticmethod
    def get_transcript(video_id: str):
        """
        Fetch the transcript for a YouTube video.

        Args:
            video_id: YouTube video ID.

        Returns:
            Transcript as a list of transcript entries.

        Raises:
            ValueError:
                If no transcript can be retrieved.
        """

        try:
            api = YouTubeTranscriptApi()

            transcript_list = api.list(video_id)

            try:
                transcript = transcript_list.find_transcript(["en"]).fetch()

            except Exception:
                transcript = next(iter(transcript_list)).fetch()

            return transcript

        except Exception as error:
            raise ValueError(
                f"Unable to fetch transcript: {error}"
            )
            