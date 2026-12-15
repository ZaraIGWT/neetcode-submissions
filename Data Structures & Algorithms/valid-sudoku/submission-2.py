class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        my_tuple1, my_tuple2, my_tuple3 = (0, 0, 0), (0, 0, 0), (0, 0, 0)
        digit = 0
        for r in range(len(board)):
            for c in range(len(board[0])):
                digit = board[r][c]
                if digit == '.':
                    continue
                my_tuple1 = ('row', r, digit)
                my_tuple2 = ('col', c, digit)
                my_tuple3 = ('box', (r// 3, c//3), digit)
                if my_tuple1 in seen or my_tuple2 in seen or my_tuple3 in seen:
                    return False 
                seen.add(my_tuple1)
                seen.add(my_tuple2)
                seen.add(my_tuple3)
        return True
            
                

        