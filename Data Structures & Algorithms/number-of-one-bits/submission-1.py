class Solution:
    def hammingWeight(self, n: int) -> int:


        # return the number of 1's bit LOCK IN CHUDDDDDDDDD

        count = 0
        while n: # 10111

            if n & 1 == 1:
                count+=1

            n>>=1

        return count


        