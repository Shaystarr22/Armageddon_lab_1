from utils import say_hello


def main():
    print("=== Armageddon Lab 1 CLI ===")
    name = input("Enter your name: ").strip()

    if not name:
        print("You didn't type a name. Try again next run.")
        return

    message = say_hello(name)  # function call from another module
    print(message)


if __name__ == "__main__":
    main()
