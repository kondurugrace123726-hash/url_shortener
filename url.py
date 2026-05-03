import random
import string

links = {}

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

while True:
    print("\n1. Shorten URL")
    print("2. View URLs")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        long_url = input("Enter long URL: ")
        code = generate_code()
        short_url = "short.ly/" + code
        links[short_url] = long_url
        print("Short URL:", short_url)

    elif choice == "2":
        if not links:
            print("No URLs created.")
        else:
            for short, long in links.items():
                print(f"{short} -> {long}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")