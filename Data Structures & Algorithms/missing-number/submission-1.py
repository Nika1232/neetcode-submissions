class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        lenght = len(nums)
        nums.sort()
        for n in range(lenght):
            if n != nums[n]:
                return n
        return lenght
        