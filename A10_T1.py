def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    values = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                clean = line.strip()
                if clean:  # ignore empty rows
                    values.append(clean)
    except FileNotFoundError:
        print("File not found.")
        print("Program ending.")
        return

    # --- Vertically --- #
    print("# --- Vertically --- #")
    for v in values:
        print(v)
    print("# --- Vertically --- #")

    # --- Horizontally --- #
    print("# --- Horizontally --- #")
    print(", ".join(values))
    print("# --- Horizontally --- #")

    print("Program ending.")


if __name__ == "__main__":
    main()
