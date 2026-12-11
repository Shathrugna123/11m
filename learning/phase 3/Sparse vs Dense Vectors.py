from sklearn.feature_extraction.text import CountVectorizer

documents = [
    "Python is easy",
    "Python is powerful",
    "I love Python"
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(documents)

print("Sparse Matrix:")
print(X)

print("Dense Matrix:")
print(X.toarray())

print("Shape:", X.shape)
print("Non-zero values:", X.nnz)