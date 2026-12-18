class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        a = {
            "]": "[",
            ")": "(",
            "}": "{"
        }


        
        for ch in s:
            

                # peek = a[-1]
                # curr = ch
                if (stack and ch in a and stack[-1] == a[ch]): 
                    stack.pop()
                else: stack.append(ch)

        

        return not stack