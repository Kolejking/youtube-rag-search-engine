"""
Service responsible for orchestrating the RAG pipeline.
"""

from services.transcript_service import TranscriptService
from services.text_cleaner import TextCleaner
from services.chunk_service import ChunkService
from services.embedding_service import EmbeddingService
from services.vector_store import VectorStoreService


class PipelineService:
    """
    Coordinates the complete ingestion pipeline.
    """

    def __init__(self):
        """
        Initialize all pipeline services.
        """

        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStoreService()

    def process_video(
        self,
        video_url: str
    ):
        """
        Process a YouTube video and create a searchable vector database.

        Args:
            video_url:
                YouTube video URL.

        Returns:
            Dictionary containing processing information.
        """

        video_id = TranscriptService.extract_video_id(
            video_url
        )

        transcript = TranscriptService.get_transcript(
            video_id
        )

        cleaned_transcript = TextCleaner.clean_transcript(
            transcript
        )

        chunks = ChunkService.chunk_transcript(
            cleaned_transcript
        )

        embeddings = self.embedding_service.generate_embeddings(
            chunks
        )

        dimension = embeddings.shape[1]

        self.vector_store.create_index(
            dimension
        )

        self.vector_store.add_embeddings(
            embeddings,
            chunks
        )

        self.vector_store.save_index()

        return {
            "video_id": video_id,
            "chunks": len(chunks),
            "status": "success"
        }
        