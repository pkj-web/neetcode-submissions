class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        

        result = []


        top=0
        bottom=len(matrix)-1
        left=0
        right=len(matrix[0])-1


        while top <=bottom and left <= right:

            for c in range(left, right+1): # 0, 2
                
                result.append(matrix[top][c])
                

            top+=1      #0-> 1



            for r in range(top, bottom+1): # 1,2
                result.append(matrix[r][right]) # 4
        
            right-=1 # 1


            if top <= bottom:
                for c in range(right, left-1,-1): # 1, 0
                    result.append(matrix[bottom][c])

                bottom-=1 # 1

            if left<=right:
                for r in range(bottom, top-1,-1): # 1, 1
                    result.append(matrix[r][left])
                left+=1

        return result