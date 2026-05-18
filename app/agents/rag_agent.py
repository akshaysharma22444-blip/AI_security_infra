"""
rag_agent.py

Mock RAG (Retrieval-Augmented Generation) Agent.

Purpose:
Simulate enterprise knowledge retrieval.

Why important?

Enterprise AI agents require:
- Internal knowledge access
- Documentation retrieval
- Historical context
- Troubleshooting intelligence
"""

import json


VECTOR_DB = (
    "rag/vector_db/vector_store.json"
)


class RAGAgent:

    def retrieve_documents(
        self,
        query: str
    ):
        """
        Simulate vector search.
        """

        with open(VECTOR_DB) as file:

            data = json.load(file)

        return {
            "query": query,
            "documents": data["documents"]
        }
