class Solution:

    from collections import defaultdict


    def isAnagram(self, s: str, t: str) -> bool:
        ht = defaultdict(int)

        for c in s:
            ht[c] += 1 

        for c in t:
            ht[c] -= 1 

        

        for k, v in ht.items():

            if v != 0:
                return False
        return True
            