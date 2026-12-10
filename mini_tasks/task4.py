import spacy
nlp = spacy.load("en_core_web_sm")
table ={}

text = """Dhiru studied at REVA University.
He knows Python, Django and MySQL.
He worked at ABC Technologies in Bangalore."""

doc = nlp(text)

for ent in doc.ents:
    table[ent.text] = ent.label_

for key, value in table.items():
    print(key, ":", value)
print(table)
