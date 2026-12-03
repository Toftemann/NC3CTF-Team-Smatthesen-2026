from pathlib import Path


def main():
    balance = 20
    print("\n        ✨  ❄  ✨")
    print("     🎄 JULEMARKEDET 🎄")
    print("  ━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("    KASSENISSENS POINTBOD")
    print("  ━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("Der dufter af gran og varme pebernødder.")
    print("🍪 Pebernødder: 10 point pr. pose")
    print("🎁 Mandelgaven: 100 point")
    print("✨ Du har fået 20 velkomstpoint.")
    while True:
        print("\n  ━━━━━━━ POINTKORT ━━━━━━━")
        print(f"  🪙  Saldo: {balance} point")
        print("  ━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print("  [1] 🍪 Køb pebernødder")
        print("  [2] 🎁 Hent mandelgaven")
        print("  [3] 👋 Forlad boden")
        choice = input("> ").strip()
        if choice == "1":
            try:
                amount = int(input("Antal: ").strip())
            except ValueError:
                print("Kassenissen kan ikke læse det antal.")
                continue
            cost = amount * 10
            if cost > balance:
                print("🪙 Der er ikke nok point på kortet.")
                continue
            balance -= cost
            print(f"🧾 Kvittering: {amount} poser pebernødder, {cost} point.")
        elif choice == "2":
            if balance < 100:
                print(f"🎁 Kassenissen peger på prisskiltet: 100 point. Du har {balance}.")
            else:
                print("\n🎁 Kassenissen finder mandelgaven under disken.")
                print("På kortet i pakken står:")
                print(Path("flag.txt").read_text().strip())
                return
        elif choice == "3":
            print("👋 Tak for nu, kom snart igen!")
            return
        else:
            print("Vælg 1, 2 eller 3 på skiltet.")


if __name__ == "__main__":
    main()

