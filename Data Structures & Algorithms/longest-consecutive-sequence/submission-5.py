class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        count = 1
        longest = 1
        if len(nums) == 0:
            return 0
        for i in range(len(nums) - 1):
            if nums[i + 1] == nums[i] + 1:
                count += 1
                if count > longest:
                    longest = count
            elif nums[i + 1] == nums[i]:
                continue
            else:
                count = 1
        return longest


