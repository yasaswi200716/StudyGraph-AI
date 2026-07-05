import faiss
import numpy as np


def create_faiss_index(
        embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(
        embeddings
    )

    return index


def search_chunks(
        question_embedding,
        index,
        chunks,
        k=3):

    distances, indices = index.search(
        question_embedding,
        k
    )

    retrieved_chunks = []

    for idx in indices[0]:

        retrieved_chunks.append(
            chunks[idx]
        )

    return retrieved_chunks