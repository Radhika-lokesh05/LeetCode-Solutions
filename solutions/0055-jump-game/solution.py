1class Solution:
2    def canJump(self, nums: list[int]) -> bool:
3        r=0
4        for i in range (len(nums)):
5            if i>r:
6                return False
7            else:
8                r=max(r,i+nums[i])
9        return True
10
11       