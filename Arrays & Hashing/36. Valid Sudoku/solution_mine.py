class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        ROWS, COLS = len(board), len(board[0])

        for r in range(ROWS):
            set_row = set()
            for c in range(COLS):
                if board[r][c] in set_row:
                    return False
                if board[r][c] != '.':
                    set_row.add(board[r][c])
       
        for c in range(COLS):
            set_col = set()
            for r in range(ROWS):
                if board[r][c] in set_col:
                    return False
                if board[r][c] != '.':
                    set_col.add(board[r][c])
    
        for br in range(0, ROWS, 3):           # box top row: 0, 3, 6
            for bc in range(0, COLS, 3):       # box left col: 0, 3, 6
                set_box = set()
                for r in range(br, br + 3):
                    for c in range(bc, bc + 3):
                        if board[r][c] in set_box:
                            return False
                        if board[r][c] != '.':
                            set_box.add(board[r][c])
        return True