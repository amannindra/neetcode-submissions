class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        l = 0
        r = k
        mini = float("inf")
        nums = sorted(nums)
        print(f"sorted: {nums}")
        while r < len(nums) + 1:
            print(f"each test: {nums[l:r]}")
            test = max(nums[l:r]) - min(nums[l:r])
            if test < mini:
                mini = test
                # print(f"{nums[l]} : {nums[r]}, {test}")
            r += 1
            l += 1
        return mini
            
        