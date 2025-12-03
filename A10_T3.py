import sys

def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
    n = len(PValues)
    for iteration in range(n - 1):
        for i in range(n - iteration - 1):
            if PAsc:
                if PValues[i] > PValues[i + 1]:
                    PValues[i], PValues[i + 1] = PValues[i + 1], PValues[i]
            else:
                if PValues[i] < PValues[i + 1]:
                    PValues[i], PValues[i + 1] = PValues[i + 1], PValues[i]
    return None

def readValues(filename: str) -> list[int]:
    values = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            clean = line.strip()
            if clean:
                values.append(int(clean))
    return values

def main() -> None:
    print("Program starting.")

    if len(sys.argv) == 2:
        filename = sys.argv[1]
    else:
        filename = input("Insert filename: ")

    values = readValues(filename)

    print(f"Raw '{filename}' -> ", end="")
    print(", ".join(str(v) for v in values))

    asc_values = values.copy()
    bubbleSort(asc_values, True)
    print(f"Ascending '{filename}' -> ", end="")
    print(", ".join(str(v) for v in asc_values))

    desc_values = values.copy()
    bubbleSort(desc_values, False)
    print(f"Descending '{filename}' -> ", end="")
    print(", ".join(str(v) for v in desc_values))

    print("Program ending.")

if __name__ == "__main__":
    main()