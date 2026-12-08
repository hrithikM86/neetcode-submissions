class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        res = []
        start, end = intervals[0]
        i = 1
        n = len(intervals)

        while i < n:
            s, e = intervals[i]
            if end < s:
                res.append([start, end])
                start = s
                end = e

            elif e >= start and s <= end:
                start = min(start, s)
                end = max(end, e)
            
            i+=1

        res.append([start, end])
        return res
        