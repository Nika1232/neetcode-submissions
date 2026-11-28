from collections import Counter


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        unique = []
        count = Counter(nums)
        for num in count:
            if count[num] > len(nums) // 3:
                unique.append(num)
        return unique
