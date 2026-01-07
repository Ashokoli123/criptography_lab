def playfair_cipher(text, key, mode):
    alphabet = "abcdefghiklmnopqrstuvwxyz"
    key = key.lower().replace(" ", "").replace("j", "i")
    key_square = ""

    for letter in key + alphabet:
        if letter.isalpha() and letter not in key_square:
            key_square += letter

    text = text.lower().replace(" ", "").replace("j", "i")

    digraphs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'x'
        if a == b:
            digraphs.append(a + 'x')
            i += 1
        else:
            digraphs.append(a + b)
            i += 2

    if len(digraphs[-1]) == 1:
        digraphs[-1] += 'x'

    def encrypt(pair):
        a, b = pair
        r1, c1 = divmod(key_square.index(a), 5)
        r2, c2 = divmod(key_square.index(b), 5)
        if r1 == r2:
            return key_square[r1*5 + (c1+1)%5] + key_square[r2*5 + (c2+1)%5]
        elif c1 == c2:
            return key_square[((r1+1)%5)*5 + c1] + key_square[((r2+1)%5)*5 + c2]
        else:
            return key_square[r1*5 + c2] + key_square[r2*5 + c1]

    def decrypt(pair):
        a, b = pair
        r1, c1 = divmod(key_square.index(a), 5)
        r2, c2 = divmod(key_square.index(b), 5)
        if r1 == r2:
            return key_square[r1*5 + (c1-1)%5] + key_square[r2*5 + (c2-1)%5]
        elif c1 == c2:
            return key_square[((r1-1)%5)*5 + c1] + key_square[((r2-1)%5)*5 + c2]
        else:
            return key_square[r1*5 + c2] + key_square[r2*5 + c1]

    result = ""
    for pair in digraphs:
        result += encrypt(pair) if mode == "encrypt" else decrypt(pair)

    return result


def display_key_table(key):
    key = key.lower().replace(" ", "").replace("j", "i")
    alphabet = "abcdefghiklmnopqrstuvwxyz"
    key_square = ""

    for letter in key + alphabet:
        if letter.isalpha() and letter not in key_square:
            key_square += letter

    for i in range(0, 25, 5):
        print(" ".join(key_square[i:i+5]))


def main():
    key = input("Enter the key: ")
    display_key_table(key)
    plaintext = input("Enter the plain text: ")
    cipher = playfair_cipher(plaintext, key, "encrypt")
    print("Cipher text:", cipher)
    decrypted = playfair_cipher(cipher, key, "decrypt")
    print("Decrypted text:", decrypted)


if __name__ == "__main__":
    main()
