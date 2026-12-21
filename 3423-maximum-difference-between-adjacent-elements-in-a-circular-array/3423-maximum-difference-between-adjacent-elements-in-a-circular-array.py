class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        biggest_diff = -201
        for i in range(1, len(nums)):
            diff = abs(nums[i-1] - nums[i])
            #print(abs(nums[i-1] - nums[i]), nums[i-1], nums[i])
            if diff > biggest_diff:
                biggest_diff = diff
        if abs(nums[0] - nums[-1]) > biggest_diff:
            return abs(nums[0] - nums[-1])
        else:
            return biggest_diff
