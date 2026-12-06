class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            current = stones.pop() - stones.pop()
            if current > 0:
                stones.append(current)

        if not stones:
            return 0
        else:
            return stones[0]