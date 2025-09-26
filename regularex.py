import re

"""
def validate_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if re.match(pattern, email):
        return True
    return False

# Usage
print(validate_email("test@example.com"))  
print(validate_email("not_an_email"))      
text = "Find all words in this sentence!"
words = re.findall(r'\b\w+\b', text)
print(words) 
text = "Hello World!"
new_text = re.sub(r'World', 'Python', text)
print(new_text) 
 """
text="shravani is a brave girl"
x =re.compile(text)
print(x)
