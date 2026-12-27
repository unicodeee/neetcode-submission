class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
    
        mp = {}
        N = len(s)
        l = 0
        res = 0
        for i in range(N):
            if s[i] in mp:
                l = max(l, mp[s[i]] + 1)
            
            mp[s[i]] = i
            res = max(res, i - l + 1)

        return res