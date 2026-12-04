class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []
        for i, n in enumerate(nums):
            if n == nums[i - 1] and i > 0:
                continue
            target = -n
            l = i + 1
            r = len(nums) - 1
            while l < r:
                if nums[l] + nums[r] == target:
                    output.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l - 1] and l < r: 
                        l += 1
                elif nums[l] + nums[r] < target:
                    l += 1
                else: 
                    r -= 1
        return output