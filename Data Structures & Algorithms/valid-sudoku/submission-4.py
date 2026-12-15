class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        digit = 0
        keys = []
        for r in range(len(board)):
            for c in range(len(board[0])):
                digit = board[r][c]
                if digit == '.':
                    continue
                keys = [('row', r, digit), ('col', c, digit), ('box', (r// 3, c//3), digit)]
                if any (key in seen for key in keys):
                    return False
                seen.update(keys)
        return True
            
                

        