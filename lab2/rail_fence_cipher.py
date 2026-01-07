def rail_fence_cipher(text):
    encrypted_text =[]
    for i in range (len(text)):
        if i %2 ==0:
            encrypted_text.append(text[i])
    for i in range(len(text)):
        if i %2 ==1:
            encrypted_text.append(text[i])
    return "".join(encrypted_text)

def rail_fence_decipher(text):
    length =len(text)
    if length % 2 ==0:
        k=length //2
    else:
        k=(length // 2)+1

    decipher_text=[' ']*length
    for i in  range(k):
        decipher_text[i * 2] =text[i]
    j =1
    for i in range(k,length):
        decipher_text[j] =text[i]
        j += 2
    return "".join(decipher_text)

def main():
    print("\t\t RAIL FENCE TECHNIQUE")
    text=input("Enter the input string:")
    
    #ciphering
    encrypted_text=rail_fence_cipher(text)
    print(" Cipher text  after applying rail fence:")
    print(encrypted_text)

    #decophering
    decrypted_text=rail_fence_decipher(encrypted_text)
    print("Text after decruption:")
    print(decrypted_text)

if __name__ == "__main__":
    main()


