class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row_set = set()
            col_set = set()
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in row_set:
                        print('Duplicate in Rows')
                        return False
                    
                    row_set.add(board[i][j])
                
                if board[j][i] != ".":
                    if board[j][i] in col_set:
                        print('Duplicate in Columns')
                        return False
                    
                    col_set.add((board[j][i]))
            
            for i in range(0, 9, 3):
                for j in range(0, 9, 3):
                    sub_matrix=set()
                    for r in range(i, i+3):
                        for c in range(j, j+3):
                            if board[r][c] != ".":
                                if board[r][c] in sub_matrix:
                                    print('Duplicate in Sub- Matrix')
                                    return False
                            
                            sub_matrix.add(board[r][c])

        print('Gaand Phaad Sudoku')
        return True

