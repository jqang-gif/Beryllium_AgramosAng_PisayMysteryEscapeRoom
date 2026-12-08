from cipher_puzzle import CipherPuzzle
from code_vault import CodeVault
from logic_puzzle import LogicPuzzle

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]


def print_escape_success():
    print("====================================")
    print("ESCAPE SUCCESSFUL!")
    print("You have unlocked the laboratory")
    print("====================================")

def run_puzzle(puzzle):
    print()
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_right = puzzle.check_answer(user_answer)
    print()

    if is_right:
        print(f"Correct! {puzzle.puzzle_name} unlocked.")
        return True

    attempts = puzzle.get_attempts()
    remaining = max(0, 3 - attempts)
    print(f"Incorrect! Attempts used: {attempts} | Remaining: {remaining}")

    if puzzle.is_locked_out():
        print(f"SECURITY WARNING: {puzzle.puzzle_name} is now locked out!")

    return False

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


def view_progress():
    current = get_current_puzzle()
    print("===== PUZZLE PROGRESS =====")

    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif puzzle == current:
            status = "SECURITY LOCKED" if puzzle.is_locked_out() else "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")

    print()


def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total += attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total}")
    print()

def solve_current_puzzle():
    current = get_current_puzzle()

    if current is None:
        print_escape_success()
        return

    if current.is_locked_out():
        print(f"SECURITY WARNING: {current.puzzle_name} is locked out.")
        print("You cannot continue this puzzle.")
        return

    solved_now = run_puzzle(current)

    if solved_now:
        next_puzzle = get_current_puzzle()
        if next_puzzle is None:
            print_escape_success()
        else:
            print(f"Next challenge available: {next_puzzle.puzzle_name}.")
    else:
        print("Returning to main menu...")
