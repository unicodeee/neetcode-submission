class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0]
        d = 1

        for i in range(1, n + 1):
            
            if i == d * 2:
                d = i
            res.append(1 + res[i - d])

        return res
