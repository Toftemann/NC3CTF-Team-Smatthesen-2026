def encrypt(letter):
    if letter == "_":
        return letter
    value = ord(letter) - ord("a")
    return chr(ord("a") + (5 * value + 8) % 26)


with open("flag.txt") as f:
    flag = f.read()

ciphertext = "".join(encrypt(letter) for letter in flag[4:-1])
print(ciphertext)

