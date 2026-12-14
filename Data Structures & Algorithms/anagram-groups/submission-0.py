class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        
        for str1 in strs:
            str_map = [0]*26
            for ch in str1:
                str_map[ord(ch)-97]+=1
            groups[tuple(str_map)] = groups.get(tuple(str_map),[]) + [str1]

        return [groups[x] for x in groups]