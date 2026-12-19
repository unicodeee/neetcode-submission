class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        from collections import defaultdict
        h = defaultdict(int)
        if len(s) <= 1: return len(s)
        
        i, j = 0, 0

        res = 0

        def exist(j):
            if h[s[j]] > 0:
                return True



        while j < len(s):
            while exist(j):
                h[s[i]] -= 1
                i += 1
            h[s[j]] += 1
            j += 1
            res = max(res, j - i) # update
        return res