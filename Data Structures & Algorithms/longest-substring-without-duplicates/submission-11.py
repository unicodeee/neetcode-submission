class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        

        from collections import defaultdict
        res = 0

        i = 0

        h = defaultdict(int) # 0 h["x"] = 0

        N = len(s)
        for j in range(N):
            while h[s[j]] > 0: # if dup
                h[s[i]] -= 1
                i += 1

            
            h[s[j]] += 1
            res = max(res, j - i + 1)
                
        return res
        

        # how do we check for dup
        
        # what do we do when dup
            # update i, j
        
            # keep track of the elemnts in the slide (in between i and j)

            # hash = {
            #     x: 1
            #     y: 0
            #     z: 1
            #     x:    
            # }


        # " z xy x xyz"


        # "z xyz abcxyz "
        # "0 123 abcxyz "