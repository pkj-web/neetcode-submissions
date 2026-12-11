class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        result = 0
        for i in range(0, len(nums)+1):
            result ^= i

        print(result)


        result2=0
        for i in nums:

            result2 ^=i

        print(result2)

        return result^result2