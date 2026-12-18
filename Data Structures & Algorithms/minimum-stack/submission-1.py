class MinStack:

    def __init__(self):
        self.stack = []
        self.m = 0

    def push(self, val: int) -> None:
        if not self.stack: 
            self.stack.append(0)
            self.m = val
        else: 
            diff = val - self.m
            self.stack.append(diff)
            if diff < 0: self.m = val

    def pop(self) -> None:
        if not self.stack: return None

        diff = self.stack.pop()
        # self.stack = self.stack[0:-1:1]
        if diff < 0:
            # restore previous min
            self.m = self.m - diff
        

    def top(self) -> int:
        diff = self.stack[-1]
        if diff < 0:
            return self.m
        else: 
            return diff + self.m

    def getMin(self) -> int:
        return self.m
