class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        

        dic = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        res = []

        if not digits: return res

        

        def backtrack(i, tempt):
            if i == len(digits):
                res.append( tempt[:])
                return
            

            char_list = dic[digits[i]]

            for j in range(len(char_list)):
                tempt = tempt + char_list[j]
                backtrack(i + 1, tempt)
                tempt = tempt[:-1]
            

        

        backtrack(0, "")

        return res

