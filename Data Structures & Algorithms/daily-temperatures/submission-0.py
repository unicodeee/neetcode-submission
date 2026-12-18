class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = [] # (i, tempt)

        res = [0] * len(temperatures)
    

        for i in range(len(temperatures)):
            curr_tempt = temperatures[i]

            

        
            while stack and curr_tempt > stack[-1][1]:
                print("out", i, stack[-1][0], stack[-1][1])
                print("stack:", stack)

                top = stack.pop()
                res[top[0]] = i - top[0]
                print(res)

            

            print("append", (i, curr_tempt))
            stack.append((i, curr_tempt))

        return res
                
            
            

            

        