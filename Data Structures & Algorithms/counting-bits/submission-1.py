class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        dp = {}
        for i in range(n+1):
            original = i
            bits = 0
            while i:
                if i in dp:
                    bits += dp[i]
                    break
                i = i & (i-1)
                bits+=1
            dp[original] = bits
            res.append(bits)


        return res

        