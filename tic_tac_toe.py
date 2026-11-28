import tkinter as tk

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe Game")
        self.root.geometry("400x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#2C3E50")

        self.current_player = "X"
        self.board = [""] * 9
        self.game_active = True

        # Turn & Status Display
        self.status_label = tk.Label(
            root, 
            text="Player X's Turn", 
            font=('Arial', 18, 'bold'), 
            bg="#2C3E50", 
            fg="#ECF0F1"
        )
        self.status_label.pack(pady=15)

        # 3x3 Grid Frame
        self.grid_frame = tk.Frame(root, bg="#2C3E50")
        self.grid_frame.pack()

        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                self.grid_frame, 
                text="", 
                font=('Arial', 24, 'bold'), 
                width=5, 
                height=2, 
                bg="#34495E", 
                fg="#ECF0F1",
                activebackground="#1ABC9C",
                command=lambda i=i: self.make_move(i)
            )
            btn.grid(row=i//3, column=i%3, padx=5, pady=5)
            self.buttons.append(btn)

        # Restart Button
        self.reset_btn = tk.Button(
            root, 
            text="Restart Game", 
            font=('Arial', 12, 'bold'), 
            bg="#E74C3C", 
            fg="white",
            activebackground="#C0392B",
            activeforeground="white",
            command=self.reset_game
        )
        self.reset_btn.pack(pady=20)

    def make_move(self, index):
        if self.board[index] == "" and self.game_active:
            self.board[index] = self.current_player
            
            # Distinct colors for X and O
            fg_color = "#3498DB" if self.current_player == "X" else "#E67E22"
            self.buttons[index].config(text=self.current_player, fg=fg_color)

            if self.check_winner():
                self.status_label.config(text=f"Player {self.current_player} Wins! 🎉", fg="#2ECC71")
                self.game_active = False
            elif "" not in self.board:
                self.status_label.config(text="It's a Draw! 🤝", fg="#F1C40F")
                self.game_active = False
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.status_label.config(text=f"Player {self.current_player}'s Turn")

    def check_winner(self):
        win_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Horizontal
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Vertical
            (0, 4, 8), (2, 4, 6)             # Diagonal
        ]
        for a, b, c in win_combinations:
            if self.board[a] == self.board[b] == self.board[c] != "":
                # Highlight winning line green
                self.buttons[a].config(bg="#2ECC71", fg="white")
                self.buttons[b].config(bg="#2ECC71", fg="white")
                self.buttons[c].config(bg="#2ECC71", fg="white")
                return True
        return False

    def reset_game(self):
        self.current_player = "X"
        self.board = [""] * 9
        self.game_active = True
        self.status_label.config(text="Player X's Turn", fg="#ECF0F1")
        for btn in self.buttons:
            btn.config(text="", bg="#34495E", fg="#ECF0F1")

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()