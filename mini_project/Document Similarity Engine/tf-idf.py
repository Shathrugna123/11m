from text_preprocess import preprocess_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_tfidf(clean_lines):
    v = TfidfVectorizer()
    X = v.fit_transform(clean_lines)
    similarity_matrix = cosine_similarity(X)
    return X.toarray(), v.get_feature_names_out(),similarity_matrix