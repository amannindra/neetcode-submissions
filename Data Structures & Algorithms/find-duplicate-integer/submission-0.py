class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        i = 0 
        j = 1
        while nums[i] != nums[j]:
            if i + 1 == len(nums):
                i = 0
            else:
                i += 1 
            if j + 2 >= len(nums):
                j = j + 2 - len(nums)
            else:
                j += 1
        return nums[i]
            