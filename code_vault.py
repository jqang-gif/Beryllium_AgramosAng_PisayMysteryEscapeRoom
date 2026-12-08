from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__ (self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("\nCombine the following clues:")
        print("\n1. Number of letters in the decoded")
        print("message from Puzzle 1.")
        print("\n2. Original security code from Puzzle 2.")
        print("\n3. Number of puzzles before this vault.")
        print("\n\nEnter the final 4-digit code.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        cleaned = str(user_answer).strip()

        if len(cleaned) != 4 or not cleaned.isdigit():
            self.record_attempt()
            return False

        if self.is_correct(cleaned):
            self.mark_solved()
            return True

        else:
            self.record_attempt()
            return False
