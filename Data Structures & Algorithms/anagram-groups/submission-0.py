class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {} #key is sorted string, value is list original strings
        result = []
        word = ''
        for s in strs:
            keyword = "".join(sorted(s))
            if keyword in seen: 
                seen[keyword].append(s)
            else: 
                seen[keyword] = [s]
        return list(seen.values())
  
            

        


            



        