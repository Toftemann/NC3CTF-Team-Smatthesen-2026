def check(code):
    print("[1/3] Formaliakontrol...")

    if not code.startswith("NC3{") or not code.endswith("}"):
        return False

    parts = code[4:-1].split("_")

    if len(parts) != 4:
        return False

    if parts[0] != "jeg" or parts[1] != "har":
        return False

    print("[2/3] Troværdighedskontrol...")

    if parts[2][::-1] != "girdla":
        return False

    print("[3/3] Integritetskontrol...")

    encoded = []
    for character in parts[3]:
        encoded.append(ord(character) ^ 0x5A)

    if encoded != [41, 52, 35, 62, 46]:
        return False

    return True


if __name__ == "__main__":
    print("╔════════════════════════════════╗")
    print("║ JULEMANDENS ARTIGHEDSVURDERING ║")
    print("║       Digital selvbetjening    ║")
    print("╚════════════════════════════════╝")
    print()
    print("Ansøg om at blive certificeret artig.")
    print()

    code = input("Artighedserklæring: ").strip()
    print()

    if check(code):
        print("\nTillykke! Du er nu certificeret artig.")
    else:
        print("\nDin artighedserklæring kunne ikke godkendes.")
        print("Du forbliver på listen over uartige.")

