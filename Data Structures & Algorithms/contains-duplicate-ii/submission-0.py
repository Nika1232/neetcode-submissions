class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0:
            return False

        left = 0
        window = set()

        for num in range(len(nums)):
            if num - left > k:
                window.remove(nums[left])
                left += 1

            if nums[num] in window:
                return True
            window.add(nums[num])

        return False
        