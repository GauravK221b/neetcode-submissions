class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        sorted_key = sorted(freq.keys(), key = lambda x: freq[x] ,reverse = True)
        return list(sorted_key[:k])