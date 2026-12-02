class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort()

        prevEnd = intervals[0][1]
        minNum = 0

        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]

            if start < prevEnd:
                # They overlap, so we must remove one
                minNum += 1

                if end < prevEnd:
                    # Keep the current interval because it ends earlier
                    prevEnd = end

            else:
                # They do NOT overlap
                prevEnd = end

        return minNum