from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from config.settings import SIMILARITY_THRESHOLD

def semantic_check(required_items, sentences):

    vectorizer = TfidfVectorizer().fit(required_items + sentences)
    vectors = vectorizer.transform(required_items + sentences)

    results = []

    for i, item in enumerate(required_items):
        item_vec = vectors[i]
        sentence_vecs = vectors[len(required_items):]

        sims = cosine_similarity(item_vec, sentence_vecs)[0]
        max_sim = np.max(sims)
        idx = np.argmax(sims)

        if max_sim > SIMILARITY_THRESHOLD:
            results.append({
                "item": item,
                "status": "PRESENT",
                "similarity_score": float(max_sim),
                "matched_text": sentences[idx]
            })
        else:
            results.append({
                "item": item,
                "status": "MISSING",
                "similarity_score": float(max_sim),
                "matched_text": ""
            })

    return results