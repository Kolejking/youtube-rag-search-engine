"""
Service responsible for retrieving relevant chunks from the vector database.
"""

from services.embedding_service import EmbeddingService
from services.vector_store import VectorStoreService


class RetrievalService:
    """
    Handles semantic retrieval from the vector database.
    """

    def __init__(self):
        """
        Initialize retrieval services.
        """

        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStoreService()

    def retrieve(
        self,
        question: str,
        top_k: int = 3
    ):
        """
        Retrieve the most relevant transcript chunks.

        Args:
            question:
                User's question.

            top_k:
                Number of chunks to retrieve.

        Returns:
            List of retrieved chunks.
        """

        question_embedding = self.embedding_service.generate_embeddings(
            [question]
        )

        self.vector_store.load_index()

        results = self.vector_store.similarity_search(
            query_embedding=question_embedding,
            top_k=top_k
        )

        return results