import random 
import string 
def generate_password(length):
    characters=string.ascii_letters+string.digits+string.punctuation
    password = ''.join(random.choice(characters)for _ in range(length))
    return password
def main():
    print("welcome to the password generator!")
    length=int(input("enter the desired password length:"))
    password=generate_password(length)
    print("\nyour generated password is :")
    print(password)
if __name__ == "__main__":
    main()
