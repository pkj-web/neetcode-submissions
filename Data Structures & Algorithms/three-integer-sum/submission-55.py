class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:


        nums.sort() # [-1,-1,0,1,2,4]

        array = []


        for i,j in enumerate(nums):


            if i > 0 and j == nums[i-1]:
                continue

            if j > 0:
                break

            l=i+1
            r=len(nums)-1


            while l < r:
                threeSum = nums[l] + nums[r] +nums[i] 

                if threeSum < 0:
                    l+=1
                    
                elif threeSum > 0:
                    r-=1
                    
                else:
                    array.append([nums[l], nums[r], nums[i]])
                    l+=1
                    r-=1


                    while l < r and nums[l] == nums[l-1]:
                        l+=1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                        

        return array


            
        