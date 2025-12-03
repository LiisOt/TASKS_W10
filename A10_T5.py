import sys

def recursiveFactorial(PNum: int) -> int:
    # Base case
    if PNum <= 1:
        return 1
    # Recursive case
    return PNum * recursiveFactorial(PNum - 1)

def main() -> None:
    print("Program starting.")

    try:
        user_input = input("Insert factorial: ")
        num = int(user_input)
    except ValueError:
        print("Invalid input.")
        print("Program ending.")
        return

    result = recursiveFactorial(num)

    print(f"Factorial {num}!")
    print(f"{num} = {result}")

    print("Program ending.")

if __name__ == "__main__":
    main()