class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        res = []

        for r in range(len(nums)):
            heapq.heappush(heap, (-nums[r], r))

            l = r - k + 1
            while heap[0][1] < l:
                heapq.heappop(heap)

            if r >= k-1:
                res.append(-heap[0][0])

        return res

        