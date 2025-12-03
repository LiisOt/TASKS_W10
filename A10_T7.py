import random

random.seed(1234)

def layMines(PMineField: list[list[int]], PMines: int):
    rows = len(PMineField)
    cols = len(PMineField[0]) if rows > 0 else 0
    placed = 0
    while placed < PMines:
        r = random.randint(0, rows - 1)
        c = random.randint(0, cols - 1)
        if PMineField[r][c] != 9:
            PMineField[r][c] = 9
            placed += 1
    return None

def calculateNearbys(PMineField: list[list[int]]) -> None:
    rows = len(PMineField)
    cols = len(PMineField[0]) if rows > 0 else 0
    for r in range(rows):
        for c in range(cols):
            if PMineField[r][c] == 9:
                continue
            count = 0
            for dr in [-1,0,1]:
                for dc in [-1,0,1]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if PMineField[nr][nc] == 9:
                            count += 1
            PMineField[r][c] = count
    return None

def generateMinefield(PMineField: list[list[int]], PRows: int, PCols: int, PMines: int) -> None:
    PMineField.clear()
    for _ in range(PRows):
        PMineField.append([0]*PCols)
    layMines(PMineField, PMines)
    calculateNearbys(PMineField)
    return None

def main() -> None:
    MineField: list[list[int]] = []
    print("Program starting.")

    while True:
        print("Options:")
        print("1 - Generate minesweeper board")
        print("2 - Show generated board")
        print("3 - Save generated board")
        print("0 - Exit")
        choice = input("Your choice: ")

        if choice == "1":
            try:
                rows = int(input("Insert rows: "))
                cols = int(input("Insert columns: "))
                mines = int(input("Insert mines: "))
            except ValueError:
                print("Invalid input. Try again.")
                continue
            if mines > rows * cols:
                print("Too many mines. Try again.")
                continue
            generateMinefield(MineField, rows, cols, mines)

        elif choice == "2":
            if not MineField:
                print("No board generated yet.")
                continue
            for row in MineField:
                print(row)

        elif choice == "3":
            if not MineField:
                print("No board generated yet.")
                continue
            filename = input("Insert filename: ")
            try:
                with open(filename, "w") as f:
                    for row in MineField:
                        f.write(",".join(str(v) for v in row) + "\n")
                print(f"Board saved to {filename}.")
            except Exception as e:
                print(f"Failed to save file: {e}")

        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Invalid option.")

    print("Program ending.")

if __name__ == "__main__":
    main()
