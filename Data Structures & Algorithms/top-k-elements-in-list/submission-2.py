class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts.setdefault(num, 0)
            counts[num] += 1

        freq = [[] for i in range(len(nums) + 1)]
        for key in counts:
            freq[counts[key]].append(key)

        result = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                result.append(num)
            if len(result) == k:
                return result


        
