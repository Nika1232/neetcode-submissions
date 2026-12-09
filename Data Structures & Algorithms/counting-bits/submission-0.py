class Solution:
    def countBits(self, n: int) -> List[int]:
        bits = []
        for num in range(n+1):
            result = sum(1 for n in bin(num)[2:] if int(n) == 1)
            bits.append(result)
        return bits
        