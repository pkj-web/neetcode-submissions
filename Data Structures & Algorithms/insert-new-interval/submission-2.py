class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:


        res = []


        for i in range(len(intervals)):

            if intervals[i][1] < newInterval[0]: # ex 2 logic 
                res.append(intervals[i])

            elif intervals[i][0] > newInterval[1]: # example 2 lgoic
                res.append(newInterval)
                res.extend(intervals[i:])
                return res

            else: # example 1 logic
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])

        res.append(newInterval) # final ex 1 lgoic

        return res

        