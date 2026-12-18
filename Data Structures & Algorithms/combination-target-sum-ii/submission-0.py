class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        candidates.sort()

        ss = []
        def sub(i, subset, total ):
            if total == target:
                res.append(subset[:])
                return

            if i >= len(candidates) or total > target:
                return

            
            subset.append(candidates[i])
            sub(i + 1, subset, total + candidates[i] )

            subset.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
                
            sub(i + 1, subset, total )
        

        sub(0, [], 0)
        return res
            