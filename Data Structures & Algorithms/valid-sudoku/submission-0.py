class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row_seen = set()
            for j in range(9):
                if board[i][j]!=".":
                    if board[i][j] in row_seen:
                        return False
                    row_seen.add(board[i][j])
        
        for j in range(9):
            col_seen = set()
            for i in range(9):
                if board[i][j]!=".":
                    if board[i][j] in col_seen:
                        return False
                    col_seen.add(board[i][j])
        
        for rb in range(3):
            for cb in range(3):
                bseen = set()
                for i in range(3):
                    for j in range(3):
                        cur = board[3*rb+i][3*cb+j]
                        if cur!=".":
                            if cur in bseen:
                                return False
                            bseen.add(cur)
        return True
