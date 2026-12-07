#Stopwords are commonly occurring words that may carry little useful information for certain NLP tasks.
import nltk

nltk.download('stopwords')


from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

text = "I am learning Python and I love programming."

# English stopwords
stop_words = set(stopwords.words('english'))

# Tokenize text
tokens = word_tokenize(text)

# to remove stopwords
filtered_words = []

for word in tokens:
    if word.lower() not in stop_words:
        filtered_words.append(word)

print(filtered_words)