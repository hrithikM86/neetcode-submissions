class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = {}
        for s in s1:
            count[s] = count.get(s, 0) + 1

        l, r = 0, 0
        n = len(s2)

        while r < n:
            count[s2[r]] = count.get(s2[r], 0) - 1

            while count[s2[r]] < 0:
                count[s2[l]] += 1
                l += 1

            if len(s1) == r - l + 1:
                return True

            r += 1

        return False