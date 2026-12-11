import nltk
from nltk.tokenize import sent_tokenize

nltk.download('punkt_tab')

text = "Python is powerful. NLP is interesting. I am learning NLTK."

sentences = sent_tokenize(text)

print(sentences)
print("Total sentences:", len(sentences))