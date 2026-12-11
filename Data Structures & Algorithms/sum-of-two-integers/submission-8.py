class Solution:
    def getSum(self, a: int, b: int) -> int:
        

        # return sum of two ints with no + or -

        # example 2

        #  0100 = 4
        #  0111 = 7

        #  1011 = 11
        
        # for neagtives adn 8 Fs for 32 bit adn each f is 4 bits
        mask = 0xFFFFFFFF

        a = a & mask
        b = b & mask

        while b:
            
            # Whole approach:
            result = (a ^ b) & mask # 0100 ^ 0111 = 0011     , 1011
            carry  = (a & b) & mask #  0100 & 0111 = 0100       , 0000
            

            carry = (carry << 1) & mask # 1000        , 0000

            a = result # 0011       , 1011
            b = carry # 1000      , 0000



        if a > 0x7FFFFFFF:
            a = a - 0x100000000

        return a
            
            



