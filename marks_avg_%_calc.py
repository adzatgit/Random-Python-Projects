#!/usr/bin/env python3

import time
BANNER = r'''
    __  ___           __        ______      __
   /  |/  /___ ______/ /_______/ ____/___ _/ /____
  / /|_/ / __ `/ ___/ //_/ ___/ /   / __ `/ / ___/
 / /  / / /_/ / /  / ,< (__  ) /___/ /_/ / / /__
/_/  /_/\__,_/_/  /_/|_/____/\____/\__,_/_/\___/
'''
def main():
    print(BANNER)
    time.sleep(0.5)
    SUBJECTS = int(input("Enter the number of subjects: "))
    MAX_MARKS = int(input("Enter the maximum marks for each subject: "))
    time.sleep(0.5)
    print(f"Enter your marks for all {SUBJECTS} subjects (out of {MAX_MARKS}):")
    time.sleep(0.5)
    marks = [float(input(f"Marks for subject {i}: ")) for i in range(1, SUBJECTS + 1)]
    total = sum(marks)
    while True:
        choice = input(
            "Do u want to calculate your average marks or average percentage marks? "
            "(Enter 1 for average, 2 for percentage, 3 to exit): "
        )
        if choice == "1":
            time.sleep(0.5)
            print("Your average marks are:", total / SUBJECTS)
        elif choice == "2":
            time.sleep(0.5)
            print(f"Your average percentage marks are: {total / (SUBJECTS * MAX_MARKS) * 100}%")
        elif choice == "3":
            time.sleep(0.5)
            print("Exiting...")
            time.sleep(0.5)
            break
        else:
            print("Invalid choice, please enter 1, 2, or 3.")
if __name__ == "__main__":
    main()
