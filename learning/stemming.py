#Stemming removes word endings to reduce related words to a common root-like form.
import nltk
from nltk.stem import PorterStemmer

ps = PorterStemmer()

words = ["playing", "played", "studies", "running", "happiness"]

for word in words:
    print(word, "→", ps.stem(word))