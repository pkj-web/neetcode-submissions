class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        

        array = [1] * len(nums)

        prefix = 1

        for i in range(len(nums)):

            array[i] = prefix
            prefix*=nums[i]

        suffix = 1

        for i in range(len(nums)-1, -1, -1):

            array[i] *= suffix
            suffix *= nums[i]

        return array