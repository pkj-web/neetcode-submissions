class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort() # [1,2], 1,4, 2,4
        res = 0
        prevEnd = intervals[0][1] # 2 # The ending point of the last interval we decided to keep.

        for start, end in intervals[1:]:

            if start < prevEnd:
                res+=1

                if prevEnd > end:
                    prevEnd = end

            else:

                prevEnd = end
           


        return res