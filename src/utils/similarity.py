from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(item, text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([item, text])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return score