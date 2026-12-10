import spacy

nlp = spacy.load("en_core_web_sm")
text = "Dhiru joined Google in Bangalore on December 10, 2026."

doc=nlp(text)

for ent in doc.ents:
    print(ent.text,ent.label_)