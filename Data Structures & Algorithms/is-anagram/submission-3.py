class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)

    ''''
    def isAnagram(self, s: str, t: str) -> bool:
        book = {}
        for s_char in s:
            book{s_char} = book.get(s_char, 0)+ 1
        for t_char in t: 
            if book.get(t_char, 0) == 0:
                return False
            else:
                book{t_char} = book.get(t_char, 0) - 1
        for key in book: 
            if book.get(key) != 0:
                return False
        return True
        '''


    



        