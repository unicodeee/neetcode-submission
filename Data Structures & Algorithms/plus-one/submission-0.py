class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        
        digits.reverse()
        
        carry = 1
        for i in range(len(digits)):
            num = digits[i] + carry
            carry = num // 10
            digits[i] = num % 10
        
        if carry:
            digits.append(carry)
        
        digits.reverse()
        return digits

        