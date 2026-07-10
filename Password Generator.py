import random
import string
print("Welcome to Password Generator!!")
length=int(input("Give the length of the password that you want to generate: "))
pool= string.ascii_lowercase + string.ascii_uppercase+ string.digits
password=""
for i in range(length):
    password+=random.choice(pool)

print(f"The password generated for you is {password}")




print("Welcome to Password Generator!!")
length=int(input("Give the length of the password that you want to generate: "))
if length<4:
    print("Password length should be at least 4 to include all character types.")
else:
    lower_char=random.choice(string.ascii_lowercase)
    upper_char=random.choice(string.ascii_uppercase)
    digit_char=random.choice(string.digits)
    password_chars=[lower_char, upper_char, digit_char]
    remaining = length - 4
    pool=string.ascii_lowercase+string.ascii_uppercase+string.digits
    for i in range(remaining):
        password_chars.append(random.choice(pool))
    random.shuffle(password_chars)
    password="".join(password_chars)
    print(f"The password generated for you is {password}")
