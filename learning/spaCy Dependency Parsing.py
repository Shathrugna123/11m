import spacy

nlp = spacy.load("en_core_web_sm")

text = "Dhiru developed an AI application using Python."

doc = nlp(text)

for token in doc:
    print("Word:", token.text)
    print("Dependency:", token.dep_)
    print("Head:", token.head.text)
    print("Children:", [child.text for child in token.children])
    print("Ancestors:", [ancestor.text for ancestor in token.ancestors])
    print("Subtree:", [word.text for word in token.subtree])
    print("----------------")

#Property	        What it does
#token.text	        Gets the word
#token.dep_	        Gets its dependency label
#token.head	        Gets the word it depends on
#token.children	    Gets its direct child words
#token.subtree	    Gets all words in its dependency subtree
#token.ancestors	Gets the words above it in the dependency tree