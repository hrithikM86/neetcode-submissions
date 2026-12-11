class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0

        for i in range(32):
            aBit = a & 1
            a >>= 1

            bBit = b & 1
            b >>= 1

            sum_bit = aBit ^ bBit ^ carry
            carry = (aBit & bBit) | (aBit & carry) | (bBit & carry)

            res |= sum_bit << i

        # Convert unsigned result to signed integer
        if res & (1 << 31):
            res = res - (1 << 32)

        return res