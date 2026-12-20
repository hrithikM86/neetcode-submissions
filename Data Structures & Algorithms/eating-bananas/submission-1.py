class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        while left <= right:
            mid = (left + right) // 2

            hours = self.hours_required(mid, piles)

            if hours > h:
                left = mid + 1
            else:
                right = mid - 1

        return left

    def hours_required(self, k, piles):
        total_hr = 0

        for pile in piles:
            total_hr += (pile + k - 1) // k

        return total_hr