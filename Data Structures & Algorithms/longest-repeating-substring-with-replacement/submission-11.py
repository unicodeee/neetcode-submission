class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        
        from collections import defaultdict

        count = defaultdict(int)
        mf = 0

        res = 0

        l = 0

        

        def maxf(count):
            m = 0
            for i in range(ord('A'), ord('Z') + 1):
                m = max(m, count[chr(i)])
            return m

        for r, c in enumerate(s):
            # check freq

            count[c] = 1 + count.get(c, 0)
            mf = maxf(count)

            while (r - l + 1) - mf  > k:
                # - count
                # shrinks
                count[s[l]] -= 1
                l += 1
                mf = maxf(count)


            # print("l, r:", l, r, c, count, mf, res)    
            res = max(res, (r - l + 1))

        return res
                