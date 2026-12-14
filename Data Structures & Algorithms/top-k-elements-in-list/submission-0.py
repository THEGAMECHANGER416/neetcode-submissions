class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}
        for x in nums:
            freq_map[x] = freq_map.get(x,0) + 1
        
        out = dict(sorted(freq_map.items(), key=lambda item: item[1]))
        return list(out.keys())[-k:]