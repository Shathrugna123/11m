
import math

documents = {
    1: "Python is a programming language",
    2: "Python is used in machine learning",
    3: "Python is useful for data science",
    4: "Deep learning uses neural networks"
}

# Calculate document frequency
df = {}

for document in documents.values():
    words = set(document.lower().split())

    for word in words:
        df[word] = df.get(word, 0) + 1

# Calculate IDF
N = len(documents)

idf = {}

for word, count in df.items():
    idf[word] = math.log(N / count)

# Display results
for word, score in idf.items():
    print(word, ":", round(score, 3))
