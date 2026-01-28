import random
import string

def generate_password(length):
    # add all characters
    all_chars = string.ascii_letters + string.digits + string.punctuation
    
    # pick randomly characters 
    password = "".join(random.choice(all_chars) for i in range(length))
    
    return password

# input from user 
size = int(input("Password ki length kitni honi chahiye? = "))
print("Aapka naya password hai:", generate_password(size))