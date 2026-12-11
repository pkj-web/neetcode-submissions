class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        

        # brute force apprach
        expected_total = 0

        cur_total = sum(nums)
        for i in range(0, len(nums) + 1):

            expected_total += i

        print(expected_total) # 3
        print(cur_total) # 2

        return expected_total - cur_total