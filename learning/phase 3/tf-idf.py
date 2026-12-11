from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Python is easy",
    "Python is powerful",
    "I love Python"
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents)

print(vectorizer.get_feature_names_out())

print(X.toarray())