class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #check rows
        for row in board:
            seen = set()
            for num in row:
                if num == ".":
                    continue
                if num in seen:
                    return False
                seen.add(num)
        #check columns
        for column in range(0, 9):
            seen = set()
            for row in range(0, 9):
                num = board[row][column]
                if num == ".":
                    continue
                if num in seen:
                    return False
                seen.add(num)
        #check 3x3 squares
        seen = {}
        for column in range(9):
            for row in range(9):
                num = board[row][column]
                if num == ".":
                    continue
                if num in seen.setdefault((row // 3, column // 3), set()):
                    return False
                seen[(row // 3, column // 3)].add(num)
        return True

        