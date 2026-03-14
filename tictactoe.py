import tkinter as tk
from tkinter import messagebox
import math


class TicTacToe:

    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("420x520")
        self.root.configure(bg="#6cc070")

        self.board = [""] * 9
        self.current = "X"

        self.player_symbol = "X"
        self.ai_symbol = "O"

        self.mode = "1"

        self.score = {"X": 0, "O": 0}

        self.create_ui()
        self.start_game() # Initialize logic properly on startup

    # ---------------- UI ---------------- #

    def create_ui(self):

        title = tk.Label(self.root, text="TIC TAC TOE",
                         font=("Arial", 22, "bold"),
                         bg="#6cc070", fg="white")
        title.pack(pady=10)

        mode_frame = tk.Frame(self.root, bg="#6cc070")
        mode_frame.pack()

        tk.Label(mode_frame, text="Game Mode:",
                 bg="#6cc070", fg="white").grid(row=0, column=0)

        self.mode_var = tk.StringVar(value="1")

        # Added command=self.start_game so changing mode resets the board automatically
        tk.Radiobutton(mode_frame, text="Single Player",
                       variable=self.mode_var, value="1",
                       bg="#6cc070", command=self.start_game).grid(row=0, column=1)

        tk.Radiobutton(mode_frame, text="Two Players",
                       variable=self.mode_var, value="2",
                       bg="#6cc070", command=self.start_game).grid(row=0, column=2)

        symbol_frame = tk.Frame(self.root, bg="#6cc070")
        symbol_frame.pack(pady=5)

        tk.Label(symbol_frame, text="Choose Symbol:",
                 bg="#6cc070", fg="white").grid(row=0, column=0)

        self.symbol_var = tk.StringVar(value="X")

        tk.Radiobutton(symbol_frame, text="X",
                       variable=self.symbol_var, value="X",
                       bg="#6cc070", command=self.start_game).grid(row=0, column=1)

        tk.Radiobutton(symbol_frame, text="O",
                       variable=self.symbol_var, value="O",
                       bg="#6cc070", command=self.start_game).grid(row=0, column=2)

        start_btn = tk.Button(self.root, text="Restart Game",
                              command=self.start_game)
        start_btn.pack(pady=5)

        self.canvas = tk.Canvas(self.root, width=360, height=360,
                                bg="#6cc070", highlightthickness=0)
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.play)

        score_btn = tk.Button(self.root, text="Show Scoreboard",
                              command=self.show_score)
        score_btn.pack(pady=5)

    # ---------------- BOARD ---------------- #

    def draw_board(self):

        self.canvas.delete("all")

        size = 120

        for i in range(1, 3):

            self.canvas.create_line(i * size, 0, i * size, 360,
                                    width=6, fill="white")

            self.canvas.create_line(0, i * size, 360, i * size,
                                    width=6, fill="white")

    # ---------------- START / RESET GAME ---------------- #

    def start_game(self):

        self.mode = self.mode_var.get()

        self.player_symbol = self.symbol_var.get()
        self.ai_symbol = "O" if self.player_symbol == "X" else "X"

        # "X" always goes first in standard Tic-Tac-Toe
        self.current = "X" 
        
        self.board = [""] * 9
        self.draw_board()

        # Fix: If Single Player and AI is "X", the AI must take the first turn automatically!
        if self.mode == "1" and self.ai_symbol == "X":
            self.root.after(400, self.ai_move)

    # ---------------- PLAY ---------------- #

    def play(self, event):

        col = event.x // 120
        row = event.y // 120

        index = row * 3 + col

        if index >= 9 or self.board[index] != "":
            return

        # -------- TWO PLAYER MODE --------
        if self.mode == "2":

            self.make_move(index, self.current)

            if self.check_game_end():
                return

            self.switch_player()

        # -------- SINGLE PLAYER MODE --------
        else:

            if self.current == self.player_symbol:

                self.make_move(index, self.player_symbol)

                if self.check_game_end():
                    return

                self.current = self.ai_symbol
                self.root.after(400, self.ai_move)

    # ---------------- MAKE MOVE ---------------- #

    def make_move(self, index, player):

        self.board[index] = player

        row = index // 3
        col = index % 3

        x = col * 120 + 60
        y = row * 120 + 60

        s = 35

        if player == "X":

            self.canvas.create_line(x - s, y - s, x + s, y + s,
                                    width=6, fill="white")
            self.canvas.create_line(x - s, y + s, x + s, y - s,
                                    width=6, fill="white")

        else:

            self.canvas.create_oval(x - s, y - s, x + s, y + s,
                                    width=6, outline="white")

    # ---------------- SWITCH PLAYER ---------------- #

    def switch_player(self):

        if self.current == "X":
            self.current = "O"
        else:
            self.current = "X"

    # ---------------- CHECK WINNER ---------------- #

    def check_winner(self, player):

        combos = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

        for a, b, c in combos:
            if self.board[a] == self.board[b] == self.board[c] == player:
                return True

        return False

    # ---------------- GAME END ---------------- #

    def check_game_end(self):

        if self.check_winner(self.current):

            self.score[self.current] += 1

            messagebox.showinfo("Game Over",
                                f"Player {self.current} Wins!")

            self.start_game()
            return True

        if "" not in self.board:

            messagebox.showinfo("Game Over",
                                "It's a Tie!")

            self.start_game()
            return True

        return False

    # ---------------- AI MOVE ---------------- #

    def ai_move(self):

        best_score = -math.inf
        move = None

        for i in range(9):

            if self.board[i] == "":
                self.board[i] = self.ai_symbol

                score = self.minimax(self.board, False)

                self.board[i] = ""

                if score > best_score:
                    best_score = score
                    move = i

        if move is not None:
            self.make_move(move, self.ai_symbol)

        if self.check_game_end():
            return

        self.current = self.player_symbol

    # ---------------- MINIMAX ---------------- #

    def minimax(self, board, is_max):

        if self.check_winner(self.ai_symbol):
            return 1

        if self.check_winner(self.player_symbol):
            return -1

        if "" not in board:
            return 0

        if is_max:

            best = -math.inf

            for i in range(9):

                if board[i] == "":
                    board[i] = self.ai_symbol
                    score = self.minimax(board, False)
                    board[i] = ""
                    best = max(best, score)

            return best

        else:

            best = math.inf

            for i in range(9):

                if board[i] == "":
                    board[i] = self.player_symbol
                    score = self.minimax(board, True)
                    board[i] = ""
                    best = min(best, score)

            return best

    # ---------------- SCOREBOARD ---------------- #

    def show_score(self):

        score_text = f"""
Scoreboard

Player X : {self.score['X']}
Player O : {self.score['O']}
"""

        messagebox.showinfo("Scoreboard", score_text)


if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()