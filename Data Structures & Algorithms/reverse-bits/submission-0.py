class Solution:
    def reverseBits(self, n: int) -> int:
        binary_str = format(n, '032b')
        return int(str(binary_str)[::-1], 2)
        