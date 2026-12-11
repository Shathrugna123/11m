#spaCy is a Python NLP library used for tokenization, named entity recognition, part-of-speech tagging, and other NLP tasks.
import spacy

nlp = spacy.blank("en")

text = "Python is powerful! NLP is interesting."

doc = nlp(text)

for token in doc:
    print(token.text)