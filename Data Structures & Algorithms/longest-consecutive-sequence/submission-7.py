class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sorted_num = sorted(nums)
        count = 1
        ith_count = 1

        for i in range(1, len(sorted_num)):
            if sorted_num[i] == sorted_num[i - 1]:
                continue
            if sorted_num[i] == sorted_num[i - 1] + 1:
                ith_count += 1
            else:
                ith_count = 1
            count = max(count, ith_count)
        return count