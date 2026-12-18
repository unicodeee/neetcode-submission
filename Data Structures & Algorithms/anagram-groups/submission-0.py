class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        

        from collections import defaultdict
        
        hs = defaultdict(list)
        
        for s in strs:
            count = [0] * 26
            
            for c in s:
                index = ord(c) - ord("a")
                count[index] += 1
            
            key = tuple(count)
            
            hs[key].append(s)
        

        return list(hs.values())