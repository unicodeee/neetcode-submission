class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        from collections import Counter
        mp = Counter()
        
        i = 0

        res = 0
        for j in range(len(s)):
            
            while mp[s[j]] != 0:
                mp[s[i]] -= 1
                i += 1
                
                
            
            
            mp[s[j]] += 1
            res = max(res, j - i + 1)
        

        return res

        