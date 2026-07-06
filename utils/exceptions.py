"""
Custom exceptions used throughout the project.
"""


class YouTubeRAGException(Exception):
    """
    Base exception for the application.
    """

    pass


class TranscriptExtractionError(YouTubeRAGException):
    """
    Raised when transcript extraction fails.
    """

    pass


class EmbeddingError(YouTubeRAGException):
    """
    Raised when embedding generation fails.
    """

    pass


class VectorStoreError(YouTubeRAGException):
    """
    Raised when vector store operations fail.
    """

    pass