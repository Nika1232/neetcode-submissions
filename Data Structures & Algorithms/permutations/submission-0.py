class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        combination = []
        def backtrack(path):

            if len(path) == len(nums):
                combination.append(path[:])
                return

            for num in nums:
                if num in path:
                    continue

                path.append(num)
                backtrack(path)
                path.pop()

        backtrack([])
        return combination
        