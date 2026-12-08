import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
sentence = input("Enter a sentence: ")

words = sentence.lower()
word = words.split()
result =" ".join(word)

clean = re.sub(r'[^\w\s]', '', result)

contractions = {
    "don't": "do not",
    "you're": "you are",
    "i'm": "I am",
    "can't": "cannot",
    "won't": "will not"
}

for short, full in contractions.items():
    clean = clean.replace(short, full)

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
tokens = word_tokenize(clean)

stop_words = set(stopwords.words('english'))

main_words = []
for word in tokens:
    if word not in stop_words:
        main_words.append(word)

from nltk.stem import PorterStemmer
ps =PorterStemmer()

final = []

for word in main_words:
    final.append(ps.stem(word))

print(final)

count = {}

for word in final:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print(count)
import re
import json
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('punkt_tab')
nltk.download('stopwords')

sentence = input("Enter a sentence: ")

# lowercase
clean = sentence.lower()

#  expand contractions
contractions = {
    "don't": "do not",
    "you're": "you are",
    "i'm": "i am",
    "can't": "cannot",
    "won't": "will not"
}

for short, full in contractions.items():
    clean = clean.replace(short, full)

# remove punctuation and special characters
clean = re.sub(r'[^\w\s]', '', clean)

# remove extra whitespace
clean = re.sub(r'\s+', ' ', clean).strip()

#  tokenization
tokens = word_tokenize(clean)

# Stopword removal
stop_words = set(stopwords.words('english'))

main_words = [
    word for word in tokens
    if word not in stop_words
]

#stemming
ps = PorterStemmer()
final = [ps.stem(word) for word in main_words]

print("Processed words:", final)

# Word frequency
count = {}

for word in final:
    count[word] = count.get(word, 0) + 1

print("Word frequency:", count)

#prepare JSON data
data = {
    "original_text": sentence,
    "cleaned_text": clean,
    "tokens": tokens,
    "filtered_words": main_words,
    "stemmed_words": final,
    "word_frequency": count
}

# export JSON
with open("nlp_results.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)

print("Results exported to nlp_results.json")
