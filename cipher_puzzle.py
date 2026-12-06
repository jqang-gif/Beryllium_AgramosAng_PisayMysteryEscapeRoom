from escape_puzzle import EscapePuzzle
class CipherPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====\n\nDecode the encrypted message:\nQJTBZ\n\nHint: Move each letter one position \nbackward in the alphabet.")

    def check_answer(self, user_answer):
        if self.get_status or self.is_locked_out():
            return False
        
        properanswer = str(user_answer).strip().upper()

        if self.is_correct(properanswer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False

CipherPuzzle("Cipher Terminal", "aISAY")

