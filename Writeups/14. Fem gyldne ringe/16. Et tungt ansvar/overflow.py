MAX_UINT16 = 65535
PACKAGE_WEIGHT = 5

for value in range(1, 65536):
    total = value * PACKAGE_WEIGHT
    if total > MAX_UINT16:
        print(f"Min. overflow: {value}")
        break
