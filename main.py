from game_system import solve_current_puzzle, view_attempts, view_progress


def main():
    while True:
        print()
        print("====================================")
        print("PISAY MYSTERY ESCAPE ROOM")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")

        choice = input("Enter your choice: ").strip()
        print()

        if choice == "1":
            view_progress()
        elif choice == "2":
            solve_current_puzzle()
        elif choice == "3":
            view_attempts()
        elif choice == "4":
            print("Exiting Pisay Mystery Escape Room. Stay safe!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()