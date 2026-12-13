documents = {
    1: "Python machine learning",
    2: "Python is a programming language",
    3: "Machine learning uses Python for prediction",
    4: "Deep learning uses neural networks"
}

def tokenize(text):
    return text.lower().split()


tokenized_docs = {}

for doc_id, text in documents.items():
    tokenized_docs[doc_id] = tokenize(text)

df = {}

for words in tokenized_docs.values():

    unique_words = set(words)

    for word in unique_words:
        df[word] = df.get(word, 0) + 1

total_length = 0

for words in tokenized_docs.values():
    total_length += len(words)

avgdl = total_length / len(tokenized_docs)

print("Average document length:", avgdl)

import math

N = len(tokenized_docs)

idf = {}

for word, frequency in df.items():

    idf[word] = math.log(
        1 + (N - frequency + 0.5) / (frequency + 0.5)
    )

def calculate_bm25(query, document, k1=1.5, b=0.75):

    query_words = tokenize(query)

    score = 0

    doc_length = len(document)

    for word in query_words:

        if word not in df:
            continue

        tf = document.count(word)

        word_idf = idf[word]

        numerator = tf * (k1 + 1)

        denominator = tf + k1 * (
            1 - b + b * (doc_length / avgdl)
        )

        score += word_idf * (numerator / denominator)

    return score

query = "Python machine learning"

results = []

for doc_id, words in tokenized_docs.items():

    score = calculate_bm25(query, words)

    results.append((doc_id, score))

results.sort(key=lambda x: x[1], reverse=True)

for doc_id, score in results:

    print(
        "Document:", doc_id,
        "Score:", round(score, 4),
        "Text:", documents[doc_id]
    )