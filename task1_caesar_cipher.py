"""Task 1: Caesar Cipher - encrypt and decrypt text messages."""


def caesar(text, shift, decrypt=False):
    if decrypt:
        shift = -shift
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)  # keep spaces, digits, punctuation unchanged
    return "".join(result)


def get_shift():
    while True:
        try:
            return int(input("Enter shift value (number): "))
        except ValueError:
            print("Please enter a valid whole number.")


def main():
    print("=== Caesar Cipher ===")
    while True:
        print("\n1. Encrypt\n2. Decrypt\n3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "3":
            print("Goodbye!")
            break
        if choice not in ("1", "2"):
            print("Invalid choice, try again.")
            continue
        message = input("Enter your message: ")
        shift = get_shift()
        if choice == "1":
            print("Encrypted output:", caesar(message, shift))
        else:
            print("Decrypted output:", caesar(message, shift, decrypt=True))


if __name__ == "__main__":
    main()
