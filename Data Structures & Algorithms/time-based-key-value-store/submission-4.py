class TimeMap:

    from collections import defaultdict

    def __init__(self):
        self.db: defaultdict[str, list] = defaultdict(list)    
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.db[key].append((timestamp, value))

        # print(self.db[key])
        
    def get(self, key: str, timestamp: int) -> str:

        l = self.db[key]
        res = ""

        if not l or timestamp < l[0][0]: return ""
        if timestamp >= l[-1][0]: return l[-1][1]

        # print("asd")

        left, right = 0, len(l) - 1

        while left <= right:
            mid = ( right + left ) // 2

            t, val = l[mid]

            if t == timestamp: return val
            elif t < timestamp:
                res = val
                left = mid + 1
            else: right = mid - 1
        return res 
        # for i, tupp in enumerate(l):
        #     # [(10, 'one'), (20, 'two'), (30, 'three')]
        #     t, val = tupp[0], tupp[1]
        #     if t < timestamp: res = val
        #     elif t > timestamp: break
        #     else: return val
        

        # return res

        # alice: [(1, happy), (2, sad)    ]
        
        
# 3 - alice - sad

# 2

# 1 - alice - happy

