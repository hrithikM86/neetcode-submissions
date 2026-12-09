class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = []
        intervals.sort()
        start, end = intervals[0]
        n = len(intervals)

        for i in range(1,n):
            s, e = intervals[i]
            if end <= s:
                res.append([start, end])
                start = s
                end = e
            elif e > start and s < end:
                if end >= e:
                    start = s
                    end = e
        res.append([start, end])

        return len(intervals) - len(res)
                

            




        