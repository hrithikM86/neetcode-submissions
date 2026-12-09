"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x: x.start)
        heap = []
        max_room = 0

        for interval in intervals:
            start, end = interval.start, interval.end

            while heap and heap[0] <= start:
                heapq.heappop(heap)

            heapq.heappush(heap, end)
            max_room = max(max_room, len(heap))

        return max_room





        