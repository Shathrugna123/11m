#Goal: Convert short English forms into their complete forms.
text = "I don't know what you're doing."

contractions = {
    "don't": "do not",
    "you're": "you are",
    "I'm": "I am",
    "can't": "cannot",
    "won't": "will not"
}

for short, full in contractions.items():
    text = text.replace(short, full)

print(text)