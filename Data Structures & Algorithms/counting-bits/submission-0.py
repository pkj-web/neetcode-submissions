class Solution:
    def countBits(self, n: int) -> List[int]:
        # n = 4 is 100 in binary
        # 0 -> 0, 1->1, 2->10, 3->11, 4->100

        output= []

        for i in range(n+1):
            res =0
            while i:
                


                if i & 1:
                    res+=1

            

                i>>=1
            output.append(res)
            
             

        return(output)
        