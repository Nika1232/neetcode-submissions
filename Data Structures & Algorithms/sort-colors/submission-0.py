class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums_sorted = []
        for _ in range(len(nums)):
            nums_sorted.append(min(nums))
            nums.remove(min(nums))
        nums[:] = nums_sorted
        