class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        [0,2,0,3,1,0,1,3,2,1]
        [0,2,2,3,3,3,3,3,3,3]
        [3,3,3,3,3,3,3,3,2,1]
        [0,0,2,0,2,3,2,0,0,0]
        '''
        n = len(height)
        presum = [0]*(n+1)
        postsum = [0]*(n+1)

        for i in range(1,n+1):
            j = n-i
            presum[i] = max(presum[i-1],height[i-1])
            postsum[j] = max(postsum[j+1],height[j])
        # print(presum)
        # print(postsum)
        out = 0
        for i in range(1,n+1):
            x = min(presum[i],postsum[i-1])-height[i-1]
            # print(x)
            out +=x
        
        return out
