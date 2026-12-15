class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        sorted_nums = []
        min_nums = 0
        copy = nums.copy()

        for num in nums:
            if num < min_nums:
                min_nums = num
        
        while len(sorted_nums) != len(nums):
            if min_nums in copy:
                sorted_nums.append(min_nums)
                copy.remove(min_nums)
            else:
                min_nums += 1

        return sorted_nums
        