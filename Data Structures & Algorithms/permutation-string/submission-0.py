class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_map = {chr(i): 0 for i in range(ord('a'), ord('z') + 1)}
        s2_map = {chr(i): 0 for i in range(ord('a'), ord('z') + 1)}

        for char in s1:
            s1_map[char] += 1

        for i in range(len(s1)):
            s2_map[s2[i]] += 1

        if s1_map == s2_map:
            return True

        for r in range(len(s1), len(s2)):
            s2_map[s2[r]] += 1
            s2_map[s2[r - len(s1)]] -= 1

            if s1_map == s2_map:
                return True

        return False
