sentences = [
    "I love machine learning",
    "I love deep learning",
    "Machine learning is interesting"
]

words = []

for sentence in sentences:
    words.extend(sentence.lower().split())

print(words)

vocabulary = sorted(set(words))

print(vocabulary)

word_to_id = {}

for index, word in enumerate(vocabulary):
    word_to_id[word] = index

print(word_to_id)