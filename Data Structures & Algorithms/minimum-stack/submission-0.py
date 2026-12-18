class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:

        temp = self.stack[-1]
        self.stack = self.stack[0:-1:1]
        return temp

        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        

        temp = MinStack()

        m = self.top()

        while self.stack:
            top_val = self.pop()
            if top_val < m:
                m = top_val
            temp.push(top_val)
        
        while temp.stack:
            self.push(temp.pop())

        return m
        
        
            

        

        

        
        
