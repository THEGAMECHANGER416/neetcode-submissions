class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = list(set(nums))
        n = len(nums)
        if n==0: return 0
        numset = {x : 1 for x in nums}
        start = []
        for i in range(n):
            if nums[i]-1 not in numset:
                start.append(i)
        # print(start)
        for j in start:
            x = nums[j]
            while x+1 in numset:
                numset[nums[j]]+=1
                x+=1
        # print(numset)
        return max(list(numset.values()))