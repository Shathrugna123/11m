import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

skills = [
    "Python",
    "Django",
    "TensorFlow",
    "PyTorch",
    "Machine Learning",
    "Deep Learning"
]

patterns = []
for skill in skills:
    patterns.append(nlp(skill))

matcher.add("SKILLS", patterns)

text = """
Dhiru knows Python, Django and Machine Learning.
He has also worked with PyTorch.
"""

doc = nlp(text)

matches = matcher(doc)

for match_id, start, end in matches: # explaining the match_id, start, and end   
    span = doc[start:end]
    print(span.text)