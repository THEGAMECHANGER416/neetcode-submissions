class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num2idx = {}
        for i in range(len(nums)):
            numval = target - nums[i]
            if numval in num2idx:
                return [num2idx[numval], i]
            else:
                num2idx[nums[i]] = i