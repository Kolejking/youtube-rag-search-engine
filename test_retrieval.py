from services.retrieval_service import RetrievalService

retriever = RetrievalService()

results = retriever.retrieve(
    "What is LangChain?"
)

print(results)