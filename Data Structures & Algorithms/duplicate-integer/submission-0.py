class Solution:

    from collections import defaultdict

    def hasDuplicate(self, nums: List[int]) -> bool:
        ht = defaultdict(int)

        for n in nums:
            ht[n] += 1

            if ht[n] > 1:
                return True
        return False
        