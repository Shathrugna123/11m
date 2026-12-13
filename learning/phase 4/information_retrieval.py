documents = {
    1: "Python is a programming language",
    2: "Machine learning uses Python",
    3: "Deep learning uses neural networks",
    4: "Python is used for data science",
    5: "Information retrieval finds documents"
}

def search_document(query, documents):
    results = []
    query = query.lower().split()

    for doc_id ,text in documents.items():
        text = text.lower()
        score = 0
        for word in query:
            if word in text:
                score += 1
        if score > 0:
            results.append((doc_id, score ,text))
    return results

query = "Python programming"
results = search_document(query, documents)

for doc_id, score, text in results:
    print(f"Document ID: {doc_id}, Score: {score}, Text: {text}")