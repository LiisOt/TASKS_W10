import copy
import time
from typing import Callable

# --- Reading values from file ---
def readValues(PValues: list[int]) -> str:
    PValues.clear()
    filename = input("Insert dataset filename: ")
    try:
        with open(filename, 'r') as fh:
            for line in fh:
                val = int(line.strip())
                PValues.append(val)
        return filename
    except FileNotFoundError:
        print("File not found.")
        return ""

# --- Sorting algorithms ---
def bubbleSort(PNums: list[int]) -> list[int]:
    arr = PNums
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


def quickSort(PNums: list[int]) -> list[int]:
    if len(PNums) <= 1:
        return PNums
    pivot = PNums[len(PNums)//2]
    left = [x for x in PNums if x < pivot]
    middle = [x for x in PNums if x == pivot]
    right = [x for x in PNums if x > pivot]
    return quickSort(left) + middle + quickSort(right)

# --- Measuring time ---
def measureSortingTime(PSortingAlgorithm: Callable, PArr: list[int]) -> int:
    start = time.perf_counter_ns()
    PSortingAlgorithm(PArr)
    end = time.perf_counter_ns()
    return end - start

# --- Main program ---
def main() -> None:
    Values: list[int] = []
    Results: list[str] = []
    CurrentDataset = ""

    print("Program starting.")

    while True:
        print("Options:")
        print("1 - Read dataset values")
        print("2 - Measure speeds")
        print("3 - Save results")
        print("0 - Exit")
        choice = input("Your choice: ")

        if choice == "1":
            CurrentDataset = readValues(Values)

        elif choice == "2":
            if not Values:
                print("No dataset loaded.")
                continue
            print(f"Measured speeds for dataset '{CurrentDataset}':")

            builtin_time = measureSortingTime(sorted, copy.deepcopy(Values))
            bubble_time = measureSortingTime(bubbleSort, copy.deepcopy(Values))
            quick_time = measureSortingTime(quickSort, copy.deepcopy(Values))

            print(f" - Built-in sorted {builtin_time} ns")
            print(f" - Buble sort {bubble_time} ns")
            print(f" - Quick sort {quick_time} ns")

            Results.append(f"Measured speeds for dataset '{CurrentDataset}':")
            Results.append(f" - Built-in sorted {builtin_time} ns")
            Results.append(f" - Buble sort {bubble_time} ns")
            Results.append(f" - Quick sort {quick_time} ns")

        elif choice == "3":
            if not Results:
                print("No results to save.")
                continue
            filename = input("Insert results filename: ")
            with open(filename, 'w') as fh:
                for line in Results:
                    fh.write(line + "\n")
            print(f"Results saved to {filename}).")