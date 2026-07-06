"""
Service responsible for cleaning transcript text.
"""


class TextCleaner:
    """
    Cleans transcript text while preserving metadata.
    """

    @staticmethod
    def clean_transcript(transcript):
        """
        Clean transcript entries.

        Args:
            transcript:
                Transcript returned by youtube-transcript-api.

        Returns:
            List of cleaned transcript dictionaries.
        """

        cleaned_transcript = []

        for snippet in transcript:

            cleaned_text = " ".join(
                snippet.text.split()
            )

            if not cleaned_text:
                continue

            cleaned_transcript.append(
                {
                    "text": cleaned_text,
                    "start": snippet.start,
                    "duration": snippet.duration
                }
            )

        return cleaned_transcript 
    