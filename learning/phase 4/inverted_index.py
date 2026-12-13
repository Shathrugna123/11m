documents = {
    1: "Python is a programming language",
    2: "Python is used in machine learning",
    3: "Deep learning uses neural networks",
    4: "Python is useful for data science"
}

inverted_index = {}

for doc_id, text in documents.items():
    words = text.lower().split()
    for word in words:
        if word not in inverted_index:
            inverted_index[word] = set()
        inverted_index[word].add(doc_id)

# Display inverted index
for word, doc_ids in inverted_index.items():
    print(word, ":", sorted(doc_ids))