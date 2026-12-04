class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        counts = [0]
        for num in nums:
            count = 1
            if num - 1 in numbers:
                continue
            while num + 1 in numbers:
                count += 1
                num += 1
            counts.append(count)
        return max(counts)


