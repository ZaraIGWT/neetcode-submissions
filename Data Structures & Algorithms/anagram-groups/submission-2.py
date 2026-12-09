class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        word = ''
        result = []
        for s in strs: 
            word = "".join(sorted(s))
            if word in seen:
                seen[word].append(s)
            else: 
                seen[word] = [s]
        for key in seen:
            result.append(seen[key])    
        return result        

        


            



        