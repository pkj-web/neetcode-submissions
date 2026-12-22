class Solution:
    def getSum(self, a: int, b: int) -> int:
        


        mask = 0xFFFFFFFF

        a = a & mask

        b = b & mask


        while b:

            result = (a ^ b) & mask

            carry = (a & b) & mask


            carry = (carry << 1) & mask


            a = result


            b = carry

        
        if a > 0x7FFFFFFF:
            a = a - 0x100000000

        return a

