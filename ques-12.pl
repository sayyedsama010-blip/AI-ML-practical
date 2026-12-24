import math

class TicTacToeAgent:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.human = "X"
        self.ai = "O"
        self.win_combos = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
            (0, 4, 8), (2, 4, 6)              # Diagonals
        ]

    def print_board(self):
        print()
        for i in range(0, 9, 3):
            print(f" {self.board[i]} | {self.board[i+1]} | {self.board[i+2]} ")
            if i < 6:
                print("---+---+---")
        print()

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == " "]

    def check_winner(self, player):
        return any(
            self.board[a] == self.board[b] == self.board[c] == player
            for a, b, c in self.win_combos
        )

    def is_draw(self):
        return " " not in self.board

  
    def evaluate(self, depth):
        if self.check_winner(self.ai):
            return 10 - depth   # Prefer faster wins
        elif self.check_winner(self.human):
            return depth - 10   # Prefer delaying losses
        return 0                # Draw

    
    # Adversarial Search: Minimax Algorithm

    def minimax(self, depth, is_maximizing):
        # Base cases: Terminal states
        if self.check_winner(self.ai) or self.check_winner(self.human) or self.is_draw():
            return self.evaluate(depth)

        if is_maximizing:
            best_score = -math.inf
            for move in self.available_moves():
                self.board[move] = self.ai
                score = self.minimax(depth + 1, False)
                self.board[move] = " "
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = math.inf
            for move in self.available_moves():
                self.board[move] = self.human
                score = self.minimax(depth + 1, True)
                self.board[move] = " "
                best_score = min(best_score, score)
            return best_score

    def get_best_move(self):
        best_score = -math.inf
        best_move = None

        for move in self.available_moves():
            self.board[move] = self.ai
            score = self.minimax(0, False)
            self.board[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    
    # Game Loop
   
    def play(self):
        print("=" * 40)
        print("  TIC-TAC-TOE (Adversarial Search AI)")
        print("  You are 'X' | AI Agent is 'O'")
        print("  Positions are numbered 1 to 9:")
        print("   1 | 2 | 3 ")
        print("  ---+---+---")
        print("   4 | 5 | 6 ")
        print("  ---+---+---")
        print("   7 | 8 | 9 ")
        print("=" * 40)

        while True:
            # Human's Turn
            self.print_board()
            while True:
                try:
                    choice = int(input("Enter your move (1-9): ")) - 1
                    if choice in self.available_moves():
                        self.board[choice] = self.human
                        break
                    else:
                        print("Invalid move! Spot is taken or out of range.")
                except ValueError:
                    print("Please enter a valid number between 1 and 9.")

            if self.check_winner(self.human):
                self.print_board()
                print("Congratulations! You won!")
                break
            if self.is_draw():
                self.print_board()
                print("It's a draw!")
                break

            # AI Agent's Turn
            print("\nAI Agent is thinking...")
            ai_move = self.get_best_move()
            self.board[ai_move] = self.ai

            if self.check_winner(self.ai):
                self.print_board()
                print("AI Agent wins!")
                break
            if self.is_draw():
                self.print_board()
                print("It's a draw!")
                break


if __name__ == "__main__":
    game = TicTacToeAgent()
    game.play()