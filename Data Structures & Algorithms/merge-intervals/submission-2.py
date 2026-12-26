class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        




        '''

        ex 1:

        1 2 3 4 5 6 7
        1---3
        1-------5
                  6-7

        mergre the 1-3 and 1-5 to just 1-5


        ex2:

        1 2 3
        1-2
          2-3

        mergeg the 1-2 and 2-3 to just 1-3


        '''

        intervals.sort() # very common in itervals problems


        merged = [] # merged = [[1,2] ]

        for start, end in intervals:

            if merged and start <= merged[-1][1]: # if merged is not empty and is overlapping
                merged[-1][1] = max(merged[-1][1],end) # merge



            else:
                merged.append([start,end])

        return merged




