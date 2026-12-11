class Solution:
    def missingNumber(self, nums: List[int]) -> int:


        expected_result = 0

        for i in range(0, len(nums)+1):

            expected_result ^= i

        

        print(expected_result)


        curr_result = 0

        for i in nums:

            curr_result ^= i

        print(curr_result)


        return expected_result ^ curr_result
        