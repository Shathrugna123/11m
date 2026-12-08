#Snowball Stemmer is an improved stemming algorithm that supports multiple languages and provides a more refined stemming process than the original Porter algorithm.
from nltk.stem import SnowballStemmer

stemmer = SnowballStemmer("english")

words = ["playing", "played", "studies", "running", "happiness"]

for word in words:
    print(word, "→", stemmer.stem(word))