# Lemmatization converts a word into its meaningful dictionary base form.
import nltk

nltk.download('wordnet')
nltk.download('omw-1.4')
import nltk
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

words = ["cars", "studies", "playing", "running", "happiness"]

for word in words:
    print(word, "→", lemmatizer.lemmatize(word ,pos='v'))  # 'v' indicates that the word is a verb