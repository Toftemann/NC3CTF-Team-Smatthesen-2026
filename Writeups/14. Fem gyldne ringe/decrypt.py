def decrypt(letter):
    if letter == "_":
        return letter
    value = ord(letter) - ord("a")
    return chr(ord("a") + 21 * (value - 8) % 26)

ciphertext = "givclxehzcvxc_gavmpecvucp"
print("NC3{" + "".join(decrypt(c) for c in ciphertext) + "}")
