TABEL = {
    "🎄🎄": "a", "🎄🎁": "b", "🎄⭐": "c", "🎄❄": "d", "🎄🦌": "e", "🎄🍪": "f",
    "🎁🎄": "g", "🎁🎁": "h", "🎁⭐": "i", "🎁❄": "j", "🎁🦌": "k", "🎁🍪": "l",
    "⭐🎄": "m", "⭐🎁": "n", "⭐⭐": "o", "⭐❄": "p", "⭐🦌": "q", "⭐🍪": "r",
    "❄🎄": "s", "❄🎁": "t", "❄⭐": "u", "❄❄": "v", "❄🦌": "w", "❄🍪": "x",
    "🦌🎄": "y", "🦌🎁": "z", "🦌⭐": "æ", "🦌❄": "ø", "🦌🦌": "å", "🦌🍪": "_",
}

def decode(message: str) -> str:
    if "{" in message and "}" in message:
        message = message[message.index("{") + 1 : message.rindex("}")]

    result = []
    i = 0
    while i < len(message):
        pair = message[i:i+2]
        if pair in TABEL:
            result.append(TABEL[pair])
            i += 2
        else:
            result.append("?")
            i += 1
    return "".join(result)

if __name__ == "__main__":
    with open("besked.txt", encoding="utf-8") as f:
        message = f.read().strip()
    print(f"NC3{{{decode(message)}}}")
