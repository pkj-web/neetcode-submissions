"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        

        intervals.sort(key=lambda interval: interval.start)

        minheap = []

        for interval in intervals:
            if minheap and minheap[0] <= interval.start:
                heapq.heappop(minheap) # Only happens when we can reuse a room.
            
            heapq.heappush(minheap, interval.end) # Always happens because the new meeting occupies a room until interval.end

        return len(minheap)