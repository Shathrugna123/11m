from sklearn.feature_extraction.text import CountVectorizer

sentences = [
    "Python is easy",
    "Python is powerful",
    "I love Python"
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(sentences)

print(vectorizer.get_feature_names_out())
print(X.toarray())