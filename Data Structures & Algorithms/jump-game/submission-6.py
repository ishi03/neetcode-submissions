class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        goal = n-1 # we have to reach till here
        for i in range(n-1, -1, -1):
            if i + nums[i] >= goal:
                goal = i # we have to reach till here
            
        return goal == 0
        