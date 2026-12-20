class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1  # k
        right = max(piles)  # k
        res = float("inf")  # k

        while left <= right:
            mid = (left + right) // 2  # k

            hours_ = self.babanas_per_hour(mid, piles)  # h

            if hours_ <= h:
                res = min(res, mid)
            
            if hours_ > h:
                left = mid + 1

            else:
                right = mid - 1

        return res

    def babanas_per_hour(self, k, piles):
        total_hr = 0

        for i in range(len(piles)):
            if piles[i] % k == 0:
                total_hr += piles[i] // k
            else:
                total_hr += piles[i] // k + 1

        return total_hr
