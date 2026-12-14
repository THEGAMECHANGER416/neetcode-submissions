class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre_prod = [1]*(n+1)
        for i in range(1,n+1):
            pre_prod[i] = pre_prod[i-1]*nums[i-1]
        
        suf_prod = [1]*(n+1)
        for i in range(n-1,-1,-1):
            suf_prod[i] = suf_prod[i+1]*nums[i]
        
        out = []
        for i in range(n):
            out.append(pre_prod[i]*suf_prod[i+1])
        return out
