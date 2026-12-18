class Solution:

    

    def encode(self, strs: List[str]) -> str:

        all = ""

        for st in strs:

            all = all + str(len(st)) + "a"  + st

        

        return all



    def decode(self, s: str) -> List[str]:

        print(s)
        
        num = ""

        start = 0

        res = []

        for i, v in enumerate(s):

            if start > i:
                continue
            if v == "a":
                num = s[start: i]
                
                # print(i)
                # print(num)

                real_str = s[i + 1: i + 1 + int(num)]
                res.append(real_str)

                start = i + int(num) + 1
        return res
            
            