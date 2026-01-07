def encipher():
    input_text = input("\nEnter plain text: ")
    key = input("Enter key value: ").upper()
    print("\nResultant cipher text: ", end="")

    j = 0
    for i in range(len(input_text)):
        if input_text[i].isalpha():
            if j >= len(key):
                j = 0

            char_input = ord(input_text[i].upper()) - 65
            char_key = ord(key[j]) - 65

            cipher_char = chr(65 + (char_input + char_key) % 26)
            print(cipher_char, end="")
            j += 1
        else:
            print(input_text[i], end="")


def decipher():
    input_text = input("\nEnter cipher text: ")
    key = input("Enter key value: ").upper()
    print("\nResultant deciphered text: ", end="")

    j = 0
    for i in range(len(input_text)):
        if input_text[i].isalpha():
            if j >= len(key):
                j = 0

            char_input = ord(input_text[i].upper()) - 65
            char_key = ord(key[j]) - 65

            decipher_char = chr(65 + (char_input - char_key) % 26)
            print(decipher_char, end="")
            j += 1
        else:
            print(input_text[i], end="")


def main():
    while True:
        print("\n\n1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            encipher()
        elif choice == 2:
            decipher()
        elif choice == 3:
            break
        else:
            print("Please enter a valid option.")


if __name__ == "__main__":
    main()
