import spacy

nlp = spacy.load("en_core_web_sm")

text = "The children are playing and running in the parks."

doc = nlp(text)

for token in doc:
    print(token.text, "→", token.lemma_)