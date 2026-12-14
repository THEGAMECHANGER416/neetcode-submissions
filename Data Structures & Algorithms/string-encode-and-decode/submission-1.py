class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for str1 in strs:
            out+=str(str(len(str1))+"#"+str1)
        return out
    def decode(self, s: str) -> List[str]:
        out = []
        i = 0
        while i<len(s):
            cur = ""
            while s[i].isdigit():
                cur += s[i]
                i+=1
            i+=1
            len1 = int(cur) if cur else 0
            out.append(s[i:i+len1])
            i+=len1
        return out

