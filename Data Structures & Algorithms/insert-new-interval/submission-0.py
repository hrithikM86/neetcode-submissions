class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        n = len(intervals)
        i = 0

        s_ni, e_ni = newInterval[0], newInterval[1]

        while n > 0 and intervals[i][1] < s_ni:
            res.append(intervals[i])
            i+=1
            n-=1

        while n > 0 and intervals[i][1] >= s_ni and intervals[i][0] <= e_ni:
            s_ni = min(s_ni, intervals[i][0])
            e_ni = max(e_ni, intervals[i][1])
            n-=1
            i+=1

        res.append([s_ni, e_ni])
        if i < len(intervals):
            res.extend(intervals[i:])

        return res

