class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_reach = nums[0]
        n = len(nums)

        for i in range(1, n):
            if i > max_reach:
                return False

            max_reach = max(max_reach, i + nums[i])

        return True