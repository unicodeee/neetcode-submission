class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        N = len(nums)

        leftMax = []
        rightMax = [0] * N

        res = []
        MAX = float("-infinity")
        MAXright = float("-infinity")
        for i in range(N):
            MAX = max(MAX, nums[i])
            leftMax.append(MAX)
            if (i + 1 )% k == 0: 
                MAX = float("-infinity")

            j = N - 1 - i
            MAXright = max(MAXright, nums[j])
            rightMax[j] = MAXright
            if j % k == 0: 
                MAXright = float("-infinity")
        
        # print(leftMax)
        # print(rightMax)
        
        for i in range(N - k + 1):
            res.append(max(rightMax[i ], leftMax[i+ k - 1 ]))
        
        
        
        return res
            