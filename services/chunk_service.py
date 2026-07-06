"""
Service responsible for splitting cleaned transcripts into chunks.
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter


class ChunkService:
    """
    Splits transcript text into chunks for embedding.
    """

    @staticmethod
    def chunk_transcript(cleaned_transcript):
        """
        Create chunks from cleaned transcript.

        Args:
            cleaned_transcript:
                List of cleaned transcript dictionaries.

        Returns:
            List of chunk dictionaries.
        """

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        full_text = "\n".join(
            item["text"] for item in cleaned_transcript
        )

        chunks = splitter.split_text(full_text)

        return chunks