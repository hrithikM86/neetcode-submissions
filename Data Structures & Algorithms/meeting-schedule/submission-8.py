"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda x: x.start)
        print([[interval.start, interval.end] for interval in intervals])
        n = len(intervals)
        if n == 0:
            return True
        start, end = intervals[0].start, intervals[0].end
        

        for i in range (1, n):
            s, e = intervals[i].start, intervals[i].end
            if end > s:
                return False
            start = s
            end = e
        return True

