class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        res = []
        for p, s in zip(position, speed):
            res.append((p, s))

        res.sort(key = lambda x: x[0], reverse = True)
        # print(res)

        stack=[]

        for p, s in res:
            time = (target - p)/s
            if not stack:
                stack.append(time)
            elif time > stack[-1]:
                stack.append(time)
            
        return len(stack)
            
            

        