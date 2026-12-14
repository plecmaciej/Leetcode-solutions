class Solution:
    def subarraySum(self, nums: List[int]) -> int:
        output = 0
        for i in range(len(nums)):
            start = max(0, i - nums[i])
            output += sum(nums[start:i+1])
        return output