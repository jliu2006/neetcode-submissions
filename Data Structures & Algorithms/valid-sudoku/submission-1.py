class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # checking every row
        for row in board:
            nums = set()
            for it in row:
                if it == ".":
                    continue
                if it in nums:
                    return False
                nums.add(it)
        
        # checking every column
        for col in range(9):
            nums = set()
            for row in board:
                if row[col] == ".":
                    continue
                if row[col] in nums:
                    return False
                nums.add(row[col])
        
        # checking every 3x3
        for start_row in range(0, 9, 3):
            for start_col in range(0, 9, 3):
                nums = set()

                for i in range(3):
                    for j in range(3):
                        if board[start_row+i][start_col+j] == ".":
                            continue
                        if board[start_row+i][start_col+j] in nums:
                            return False
                        nums.add(board[start_row+i][start_col+j])
        
        return True