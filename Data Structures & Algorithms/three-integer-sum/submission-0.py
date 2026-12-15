class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        snums = sorted(nums)
        i=0
        out = []
        for i in range(len(snums)-2):
            if i>0 and snums[i]==snums[i-1]: continue
            j=i+1
            k=len(snums)-1
            while j<k:
                if snums[j]+snums[k]>-snums[i]:
                    k-=1
                elif snums[j]+snums[k]!=-snums[i]:
                    j+=1
                elif snums[j]+snums[k]==-snums[i]:
                    out.append([snums[i], snums[j], snums[k]])
                    while j<k and snums[j] == snums[j+1]: j+=1
                    while j<k and snums[k] == snums[k-1]: k-=1
                    j+=1
                    k-=1

        return out