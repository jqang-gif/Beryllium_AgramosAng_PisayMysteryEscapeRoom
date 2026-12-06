from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__("Logic Console", 15)

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====\n\nA security code is multiplied by 3,\nthen increased by 12.\nThe result is 57.\nWhat is the original security code?")

    def check_answer(self, user_answer):
        if self.get_status or self.is_locked_out():
            return False
        
        properanswer = str(user_answer).strip()

        try:
            integeranswer = int(properanswer)
        except ValueError:
            self.record_attempt()
            return False
        
        if self.is_correct(str(integeranswer)):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False



