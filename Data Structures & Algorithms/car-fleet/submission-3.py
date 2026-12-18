class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        import math

        time = []
        for i in range(len(position)):
            time.append(( position[i], speed[i]))
        

        stack = []

        times = sorted(time, key = lambda t: t[0], reverse=True)

        if times: stack.append(((target - times[0][0]) / times[0][1]))
            
        for t in times:  # ( postion, speed )
            steps = ((target - t[0]) / t[1])

            print(steps)

            if stack and steps > stack[-1]:
                stack.append(steps)
            
            # if not stack: stack.append(steps)
            

        return len(stack)
