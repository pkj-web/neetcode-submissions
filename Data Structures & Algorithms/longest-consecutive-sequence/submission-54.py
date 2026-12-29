class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        x= set(nums)
      
        longest=0
        for i in x:
            if (i-1) not in x:
                ll=1
                while (i+1) in x:
                    ll+=1
                    i+=1

                longest=max(longest,ll)

        return longest