class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        last = {ch: i for i, ch in enumerate(s)}
        res = []
        l, r = 0, 0
        for i, c in enumerate(s):
            if last[c] > r:
                r = max(r, last[c] )
            
            if i == r:
                res.append(r - l + 1)
                r = l = r + 1

        return res
                