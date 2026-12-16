class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n-1
        out = 0
        while i<j:
            cur = (j-i)*min(heights[i],heights[j])
            out = max(out,cur)
            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1
        return out