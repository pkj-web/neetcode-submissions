"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # look at the comments above since this is an object u cant treat it like a list with indexing

        intervals.sort(key=lambda interval: interval.start)

        if len(intervals) == 0:
            return True

        prevEnd = intervals[0].end
        # if overlapping return False



        for i in range(1, len(intervals)):

            start = intervals[i].start
            end = intervals[i].end

            if start < prevEnd:
                return False
            
            else:
                prevEnd = end

        return True