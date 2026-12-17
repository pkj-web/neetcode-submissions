class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        bob = set(nums) # [2,20,10,3,4,5] removes the dupe 4 
        
        longest = 0

        for i in bob:

            if (i-1) not in bob:
                count = 1

                while (i+1) in bob:
                    count+=1
                    i+=1

                longest = max(count, longest)

                

        return longest
                
