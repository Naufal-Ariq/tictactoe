import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, master):
        self.master = master
        master.title("Game Tic-Tac-Toe")
        
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.create_widgets()
        
    def create_widgets(self):
        # Membuat tombol-tombol untuk papan permainan
        for row in range(3):
            for col in range(3):
                self.buttons[row][col] = tk.Button(self.master, text="", font=("Arial", 24), width=5, height=2,
                                                    command=lambda r=row, c=col: self.on_button_click(r, c))
                self.buttons[row][col].grid(row=row, column=col)

    def on_button_click(self, row, col):
        if self.buttons[row][col]["text"] == "" and not self.check_winner():
            self.buttons[row][col]["text"] = self.current_player
            self.board[row][col] = self.current_player
            
            if self.check_winner():
                messagebox.showinfo("Game Selesai", f"Pemain {self.current_player} menang!")
                self.reset_game()
            elif self.is_draw():
                messagebox.showinfo("Game Selesai", "Permainan seri!")
                self.reset_game()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        # Mengecek baris, kolom, dan diagonal
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "":
                return True
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            return True
        return False
        
    def is_draw(self):
        # Mengecek apakah permainan seri
        for row in self.board:
            for cell in row:
                if cell == "":
                    return False
        return True

    def reset_game(self):
        # Mengatur ulang permainan
        for row in range(3):
            for col in range(3):
                self.buttons[row][col]["text"] = ""
                self.board[row][col] = ""
        self.current_player = "X"

# Bagian utama untuk menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()