"""
Service responsible for generating answers using Groq.
"""

from groq import Groq

from config import settings


class LLMService:
    """
    Handles interactions with the Groq LLM.
    """

    def __init__(self):
        """
        Initialize the Groq client.
        """

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate_answer(
        self,
        question: str,
        context: list
    ):
        """
        Generate an answer using the retrieved context.

        Args:
            question:
                User's question.

            context:
                Retrieved transcript chunks.

        Returns:
            Generated answer.
        """

        prompt = f"""
You are a helpful AI assistant.

Answer the user's question ONLY using the provided context.

If the answer cannot be found in the context, reply:
"I couldn't find that information in the video."

Context:

{"\n\n".join(context)}

Question:
{question}
"""

        response = self.client.chat.completions.create(
            model=settings.LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content