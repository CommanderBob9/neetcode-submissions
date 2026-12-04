class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #{number:frequency}
        dictionary = {}
        for i, n in enumerate(nums):
            dictionary[n] = dictionary.get(n, 0) + 1

        nums = list(set(nums))
        nums.sort(key=lambda x: dictionary[x])

        return nums[-k:]
