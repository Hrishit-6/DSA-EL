from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def expand_query(query, vocabulary, top_k=5, min_similarity=0.55):
    if not vocabulary:
        return [query.lower()]

    query_vec = model.encode([query])[0]
    vocab_vecs = model.encode(vocabulary)

    similarities = cosine_similarity([query_vec], vocab_vecs)[0]

    # Only keep terms that are actually similar
    filtered = [
        vocabulary[i]
        for i, score in enumerate(similarities)
        if score >= min_similarity
    ]

    # Take top_k from the filtered ones
    top_similar = sorted(
        filtered,
        key=lambda w: cosine_similarity([query_vec], [model.encode(w)])[0][0],
        reverse=True
    )[:top_k]

    if not top_similar:
        return [query.lower()]  # fallback to exact query only

    return list(set([query.lower()] + [t.lower() for t in top_similar]))
