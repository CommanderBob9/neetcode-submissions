class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []
        for i, n in enumerate(nums):
            target = -n
            l = i + 1
            r = len(nums) - 1
            while l < r:
                if nums[l] + nums[r] == target and [nums[i], nums[l], nums[r]] not in output:
                    output.append([nums[i], nums[l], nums[r]])
                elif nums[l] + nums[r] < target:
                    l += 1
                else: 
                    r -= 1
        return output