from collections import deque

class MinStack:

    def __init__(self):
        self.stack = deque()
        self.minStack  = deque([float('inf')])

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val <= self.minStack[-1]:
            self.minStack.append(val)

    def pop(self) -> None:
        val = self.stack[-1]
        self.stack.pop()
        if val == self.minStack[-1]:
            self.minStack.pop()

        
    def top(self) -> int:
        return self.stack[-1]
        
    def getMin(self) -> int:
        return self.minStack[-1]

        
