class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1

        lwall = height[l]
        rwall = height[r]
        l += 1
        r -= 1
        volume = 0

        while l <= r:
            if lwall < rwall:
                if height[l] < lwall:
                    volume += lwall - height[l]
                    l += 1
                else:
                    lwall = height[l]
                    l += 1

            else:
                if height[r] < rwall:
                    volume += rwall - height[r]
                    r -= 1
                else:
                    rwall = height[r]
                    r -= 1

        return volume
