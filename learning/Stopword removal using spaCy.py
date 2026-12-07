import spacy

nlp = spacy.blank("en")

text = "I am learning Python and I love programming."

doc = nlp(text)

filtered_words = []

for token in doc:
    if not token.is_stop:
        filtered_words.append(token.text)

print(filtered_words)