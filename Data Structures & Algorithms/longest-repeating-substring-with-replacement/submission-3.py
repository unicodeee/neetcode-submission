class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        max_char = 0

        result = 0

        _set = {char : 0 for char in s}

        
        for r in range(len(s)):
            
            _set[s[r]] += 1 
            max_char = max(max_char, _set[s[r]])
            
            while max_char + k < r - l + 1:
                _set[s[l]] -= 1 
                max_char = max(max_char, _set[s[l]])
                l += 1
            
            result = max(result, r - l + 1)

        return result

            