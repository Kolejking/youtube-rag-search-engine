"""
Service responsible for generating embeddings.
"""

from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """
    Generates embeddings for transcript chunks.
    """

    def __init__(self):
        """
        Load the embedding model.
        """

        self.model = SentenceTransformer(
            "BAAI/bge-small-en-v1.5"
        )

    def generate_embeddings(self, chunks):
        """
        Generate embeddings for a list of chunks.

        Args:
            chunks:
                List of text chunks.

        Returns:
            Embedding vectors.
        """

        embeddings = self.model.encode(
            chunks,
            convert_to_numpy=True
        )

        return embeddings
    