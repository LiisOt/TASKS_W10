import sys

def readValues(PFilename: str, PValues: list[int]) -> None:
    try:
        with open(PFilename, "r", encoding="utf-8") as file:
            for line in file:
                clean = line.strip()
                if clean:
                    try:
                        num = int(clean)
                        PValues.append(num)
                    except ValueError:
                        print(f"Non-integer value found: {clean}")
                        sys.exit(1)
    except FileNotFoundError:
        print("File not found.")
        sys.exit(1)
    return None

def sumOfValues(PValues: list[int]) -> int:
    total = 0
    for v in PValues:
        total += v
    return total

def productOfValues(PValues: list[int]) -> int:
    product = 1
    for v in PValues:
        product *= v
    return product

def main() -> None:
    Values: list[int] = []

    print("Program starting.")
    filename = input("Insert filename: ")

    readValues(filename, Values)

    total_sum = sumOfValues(Values)
    total_product = productOfValues(Values)

    print("# --- Sum of numbers --- #")
    print(total_sum)
    print("# --- Sum of numbers --- #")

    print("# --- Product of numbers --- #")
    print(total_product)
    print("# --- Product of numbers --- #")

    Values.clear()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()