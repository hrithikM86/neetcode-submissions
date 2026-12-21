from collections import defaultdict
import heapq


class TimeMap:
    def __init__(self):
        self.heaps = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        heapq.heappush(self.heaps[key], (timestamp, value))
        # print(self.heaps)

    def get(self, key: str, timestamp: int) -> str:
        res = float("-inf") #timestamp  
        value = '' 
        l = 0
        r = len(self.heaps[key]) - 1

        while l <= r:
            mid = (l + r) // 2

            if self.heaps[key][mid][0] == timestamp:
                return  self.heaps[key][mid][1]

            elif self.heaps[key][mid][0] < timestamp and self.heaps[key][mid][0] > res:
                res = self.heaps[key][mid][0]
                value = self.heaps[key][mid][1]

            if timestamp > self.heaps[key][mid][0]:
                l = mid + 1
            else:
                r = mid - 1

        return value

            