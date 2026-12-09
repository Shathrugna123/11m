import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt_tab")
nltk.download('averaged_perceptron_tagger_eng')

sentence = input("enter sentence")

word = word_tokenize(sentence)
print(word)

pos_tags =nltk.pos_tag(word)
print(pos_tags)

for word , tag in pos_tags:
    print(word, "-->",pos_tags)

import spacy

nlp = spacy.load("en_core_web_sm")

sentence = input()

doc = nlp(sentence)

for token in doc:
    print(token.text, token.pos_, token.tag_)