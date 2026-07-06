"""
Service responsible for answering user questions.
"""

from services.retrieval_service import RetrievalService
from services.llm_service import LLMService


class QuestionService:
    """
    Coordinates retrieval and answer generation.
    """

    def __init__(self):
        """
        Initialize question answering services.
        """

        self.retrieval_service = RetrievalService()
        self.llm_service = LLMService()

    def ask(
        self,
        question: str
    ):
        """
        Answer a user question.

        Args:
            question:
                User's question.

        Returns:
            Generated answer.
        """

        # Retrieve the most relevant transcript chunks
        retrieved_chunks = self.retrieval_service.retrieve(
            question
        )

        # Generate the final answer using the LLM
        answer = self.llm_service.generate_answer(
            question,
            retrieved_chunks
        )

        return answer