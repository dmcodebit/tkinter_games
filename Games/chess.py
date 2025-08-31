import tkinter as tk

class ChessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Game")
        self.board_size = 400
        self.square_size = self.board_size // 8
        self.canvas = tk.Canvas(self.root, width=self.board_size, height=self.board_size)
        self.canvas.pack()

        self.white_color = "light gray" 
        self.black_color = "dark grey"  
        self.selected_piece = None
        self.board = self.initialize_board()
        self.draw_board()
        self.draw_pieces()
        self.turn = "W"
        self.check = False
        self.checkmate = False

    def initialize_board(self):
        board = [["" for _ in range(8)] for _ in range(8)]
        board[7][0] = "WR"
        board[7][1] = "WN"
        board[7][2] = "WB"
        board[7][3] = "WQ"
        board[7][4] = "WK"
        board[7][5] = "WB"
        board[7][6] = "WN"
        board[7][7] = "WR"
        for i in range(8):
            board[6][i] = "WP"

        board[0][0] = "BR"
        board[0][1] = "BN"
        board[0][2] = "BB"
        board[0][3] = "BQ"
        board[0][4] = "BK"
        board[0][5] = "BB"
        board[0][6] = "BN"
        board[0][7] = "BR"
        for i in range(8):
            board[1][i] = "BP"

        return board

    def draw_board(self):
        for row in range(8):
            for col in range(8):
                color = self.white_color if (row + col) % 2 == 0 else self.black_color
                x0, y0 = col * self.square_size, row * self.square_size
                x1, y1 = x0 + self.square_size, y0 + self.square_size
                self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")

    def draw_pieces(self):
        self.canvas.delete("piece")
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    x, y = col * self.square_size + self.square_size // 2, row * self.square_size + self.square_size // 2
                    text_color = "black" if piece.startswith("W") else "white"
                    self.canvas.create_text(x, y, text=self.get_piece_symbol(piece), font=("Arial", self.square_size // 2), fill=text_color, tags="piece")

    def get_piece_symbol(self, piece):
        piece_symbols = {
            "WR": "♖", "WN": "♘", "WB": "♗", "WQ": "♕", "WK": "♔", "WP": "♙",
            "BR": "♜", "BN": "♞", "BB": "♝", "BQ": "♛", "BK": "♚", "BP": "♟"
        }
        return piece_symbols.get(piece, "")


if __name__ == "__main__":
    root = tk.Tk()
    game = ChessGame(root)
    root.mainloop()