import random
import string

def generate_password(length):
    if length < 4  :
        return "password should be at least 4 characters long."

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation


    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)

    ]
    all_chars = letters + digits + symbols
    remaining_length = length - len(password)

    for _ in range(remaining_length):
        password.append(random.choice(all_chars))


    random.shuffle(password)

    return ''.join(password)

def main():
    print("welcome to the password generator")
    try:
        length = int(input("choose password length:"))
        password = generate_password(length)
        print(f"Your generated password is: {password}")


    except ValueError:
        print("invalid number try again")


if __name__ == "__main__":
    main()
