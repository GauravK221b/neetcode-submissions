class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_set = {} # value --> index
    
        for i, num in enumerate(nums):
            rem = target - num
            if rem in hash_set:
                return [hash_set[rem], i]
            else:
                hash_set[num] = i
        return []