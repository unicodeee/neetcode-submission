class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0

        max_result = 0
        char_freq = {char: 0 for char in s}
        top_char = 0
        for r in range(len(s)):
            char_freq[s[r]] += 1
            
            top_char = max(top_char, char_freq[s[r]])
            while top_char  + k < r - l + 1:
                char_freq[s[l]] -= 1
                l += 1
            max_result = max(max_result, r - l + 1)
        return max_result