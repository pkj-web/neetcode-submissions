class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        l=0
        r=len(heights)-1

        maxArea =0

        
        while l < r:

            maxArea = max(maxArea, min(heights[l], heights[r]) * (r-l) )

            if heights[l] < heights[r]: # we move when its smaller
                l+=1

            elif heights[r] < heights[l]: # we MOVE WHEN SAMALLER
                r-=1

            else:
                l+=1
                r-=1

        return maxArea