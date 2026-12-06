import re 
#re is a built-in Python module used to search, match, and replace patterns in text.
text = "Are you learning NLP? Yes! I am."

result = re.sub(r'[^\w\s]', '', text)
print(result)

text1 = "Hello @dhiru! Python costs $500 & is 100% useful."
result1 = re.sub(r'[^\w\s]', '', text1)
print(result1)