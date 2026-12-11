import nltk
from nltk.tokenize import word_tokenize
sentences = [
    "Python is easy",
    "Python is powerful",
    "I love Python"
]
text = []

for sentence in sentences:
    text.extend(word_tokenize(sentence.lower()))

vocabulary = sorted(set(text))

word_to_id = {}

for index, word in enumerate(vocabulary):
    word_to_id[word] = index

print(word_to_id)
