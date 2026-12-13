
document = """
Python is easy. Python is powerful.
Python is used for machine learning.
"""

# Tokenization
words = document.lower().split()

# Calculate frequency
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Calculate normalized TF
total_words = len(words)

for word, count in frequency.items():
    tf = count / total_words
    print(word, ":", round(tf, 3))
