class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        def get_sort_priority(num):
            distance = abs(num - x)
            return (distance, num)

        arr.sort(key=get_sort_priority)
        return sorted(arr[:k])
        