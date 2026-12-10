import spacy

nlp = spacy.load("en_core_web_sm")

text = """
Dhiru developed an AI application.
He works at Google.
He uses Python for machine learning.
"""
doc = nlp(text)

for token in doc:
    print(
        token.text,
        token.dep_,
        token.head.text
    )
#Word	                Dependency	          Meaning
#Dhiru	                   nsubj	         Subject performing the action
#developed	                ROOT	         Main verb
#an	                        det	             Determiner
#AI	                      compound	         Part of a compound noun
#application	             dobj	         Direct object
#He	                        nsubj	         Subject
#works                     	ROOT	         Main verb
#at	                       prep	             Preposition
#Google	                    pobj	         Object of preposition
#Python	                   dobj	             Direct object
#learning	                 pobj	         Object of preposition###