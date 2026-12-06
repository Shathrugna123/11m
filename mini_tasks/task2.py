import nltk
from nltk.tokenize import word_tokenize
nltk.download('punkt')
text = "Python is powerful! NLP is interesting."
tokens = word_tokenize(text)
print(tokens)