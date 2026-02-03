import random
from fpdf import FPDF

class SudokuGenerator:
    def __init__(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]

    def is_safe(self, row, col, num):
        for x in range(9):
            if self.board[row][x] == num: return False
        for x in range(9):
            if self.board[x][col] == num: return False
        start_row, start_col = row - row % 3, col - col % 3
        for i in range(3):
            for j in range(3):
                if self.board[i + start_row][j + start_col] == num: return False
        return True

    def fill_board(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)
                    for num in nums:
                        if self.is_safe(i, j, num):
                            self.board[i][j] = num
                            if self.fill_board():
                                return True
                            self.board[i][j] = 0
                    return False
        return True

    def remove_numbers(self, clues=30):
        # Create a puzzle by removing numbers
        puzzle = [row[:] for row in self.board]
        attempts = 81 - clues
        while attempts > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            while puzzle[row][col] == 0:
                row = random.randint(0, 8)
                col = random.randint(0, 8)
            puzzle[row][col] = 0
            attempts -= 1
        return puzzle

def create_pdf(puzzle, filename="sudoku.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=24)
    
    # Title
    pdf.cell(200, 20, txt="Sudoku - Medium Difficulty", ln=1, align='C')
    pdf.ln(10)

    # Grid settings
    margin_x = 35
    margin_y = 50
    cell_size = 15

    # Draw grid
    for i in range(10):
        line_width = 1.0 if i % 3 == 0 else 0.2
        pdf.set_line_width(line_width)
        
        # Horizontal lines
        pdf.line(margin_x, margin_y + i * cell_size, 
                 margin_x + 9 * cell_size, margin_y + i * cell_size)
        # Vertical lines
        pdf.line(margin_x + i * cell_size, margin_y, 
                 margin_x + i * cell_size, margin_y + 9 * cell_size)

    # Fill numbers
    pdf.set_font("Arial", size=20)
    for i in range(9):
        for j in range(9):
            if puzzle[i][j] != 0:
                x = margin_x + j * cell_size + 4
                y = margin_y + i * cell_size + 11 # Adjust for baseline
                pdf.text(x, y, str(puzzle[i][j]))
                
    pdf.output(filename)

if __name__ == "__main__":
    gen = SudokuGenerator()
    gen.fill_board()
    # 35 clues is roughly medium
    puzzle = gen.remove_numbers(clues=35)
    create_pdf(puzzle, "sudoku_medium.pdf")
    print("PDF generated successfully: sudoku_medium.pdf")
