# python -m venv venv
# .\venv\Scripts\activate
# pip install numpy
# pip install langchain
# pip install langchain-community
# pip install -U langchain_ollama 
import json
import numpy as np
from typing import List
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable
from langchain_core.output_parsers import StrOutputParser
from langchain_core.retrievers import BaseRetriever
from langchain_ollama import OllamaLLM  # ✅ NEW import

# Load cleaned PDS
with open("pds_chunks_with_embeddings.json", "r") as f:
    pds_data = json.load(f)

# Define in-memory retriever (fixed)
class SimpleRetriever(BaseRetriever):
    def __init__(self, data: List[dict], top_k: int = 3):
        self._data = data
        self._top_k = top_k
        self._embeddings = np.array([item["embedding"] for item in data])

    def _get_relevant_documents(self, query_embedding: List[float]) -> List[Document]:
        query_vector = np.array(query_embedding)
        sims = self._embeddings @ query_vector / (
            np.linalg.norm(self._embeddings, axis=1) * np.linalg.norm(query_vector) + 1e-10
        )
        top_indices = sims.argsort()[-self._top_k:][::-1]
        return [
            Document(page_content=self._data[i]["content"], metadata={"title": self._data[i]["title"]})
            for i in top_indices
        ]

# Placeholder: Replace this with actual local embedding model
def embed_query(query: str) -> List[float]:
    # TODO: Replace with actual embedding logic
    return pds_data[0]["embedding"]  # Just for structure; not accurate

# Prompt template
prompt = ChatPromptTemplate.from_template(
    """You are a helpful assistant answering insurance policy questions using the retrieved context below.

Context:
{context}

Question:
{question}

Answer in plain language that a customer can understand.
"""
)

def create_chain():
    llm = OllamaLLM(model="llama3.2") 
    retriever = SimpleRetriever(data=pds_data, top_k=3)

    def retrieval_runnable(inputs: dict):
        question = inputs["question"]
        embedding = embed_query(question)
        docs = retriever._get_relevant_documents(embedding)
        context = "\n\n".join(f"{doc.metadata['title']}: {doc.page_content}" for doc in docs)
        return {"context": context, "question": question}

    chain: Runnable = retrieval_runnable | prompt | llm | StrOutputParser()
    return chain

# Run it
if __name__ == "__main__":
    print("How can I answer your policy question?")
    user_q = input("Your question: ")
    chain = create_chain()
    result = chain.invoke({"question": user_q})
    print("\nAnswer:\n", result)
