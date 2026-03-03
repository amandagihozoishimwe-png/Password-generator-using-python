import random
import string
def generate_password(length):
    """Generate a random password of specified length using letters only"""
    letters=string.ascii_letters #Contains both uppercase and lowercase letters 
    password= ''.join(random.choice(letters) for _ in range(length))
    return password
#Test it
password_length=8
password=generate_password(password_length)
print(f"Generated password: {password}")