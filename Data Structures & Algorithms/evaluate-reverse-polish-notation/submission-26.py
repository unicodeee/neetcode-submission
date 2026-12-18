class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        # if len(tokens) == 1:
        #     return int(tokens.pop())
        

        stack = []

        for item in tokens:

            if item not in ["+", "-", "*", "/"]:
                stack.append(int(item))
                continue
            
            val = 0
            match item:
                case "+":
                    second = int(stack.pop())
                    first = int(stack.pop())

                    val = first + second
                    
                case "-":
                    second = int(stack.pop())
                    first = int(stack.pop())
                    
                    val = first - second
                case "*":
                    second = int(stack.pop())
                    first = int(stack.pop())
                    
                    val = first * second
                case "/":
                    second = int(stack.pop())
                    first = int(stack.pop())
                    
                    val = int( first / second)
            print(val)
            stack.append(int(val))
            print( stack)

            
        return int(stack.pop())
            



            

            