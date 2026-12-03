cipher = [41, 52, 35, 62, 46]

decoded = "".join(chr(b ^ 0x5A) for b in cipher)
print(f"Ordet er: {decoded}")
