class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:



        # rotate the matrix in place by 90 degress clockise

        '''
        Input: matrix = 
        [
        [1,2],
        [3,4]
            ]

        Output: 
        [
        [3,1],
        [4,2]
            ]
        '''

        # There is an easy way to do this by: Reverse and Transpose

        # step 1: reverse the matrix (vertically)
        matrix.reverse() # [[3, 4], [1, 2]]



        # step 2: Transpose the matrix

        for i in range(len(matrix)):
            for j in range(i+1, len(matrix)):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        print(matrix) # [[3,1],[4,2]]

        
