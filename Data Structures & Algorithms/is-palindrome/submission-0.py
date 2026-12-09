class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = "".join(char for char in s if char.isalnum())
        word = word.lower()
        i = 0
        j = len(word) - 1
        while j >= i:
            if word[i] != word[j]:
                return False
            j-=1
            i+=1
        if j < i:
            return True
        