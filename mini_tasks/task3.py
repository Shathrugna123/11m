import nltk
from nltk.tokenize import sent_tokenize

nltk.download('punkt_tab')

text = "I am learning Python. Python is used in AI. NLP helps computers understand language."

sentences = sent_tokenize(text)

print(sentences)
print("Total sentences:", len(sentences))