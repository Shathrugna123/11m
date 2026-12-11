import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams

sentence = "Python is easy to learn"

tokens = word_tokenize(sentence.lower())

unigrams = list(ngrams(tokens, 1))
bigrams = list(ngrams(tokens, 2))
trigrams = list(ngrams(tokens, 3))
print ("Unigrams:", unigrams)
print ("Bigrams:", bigrams)
print ("Trigrams:", trigrams)