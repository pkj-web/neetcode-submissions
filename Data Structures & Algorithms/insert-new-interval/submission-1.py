class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        res  = []


        for i in range(len(intervals)):

            # non overlapping so no merging both the if and elif
            

            # when to introduce the newInterval pair

            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]

            # when to introduce jsut a normal interval par
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])

            else:
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])

        res.append(newInterval)
        return res
        