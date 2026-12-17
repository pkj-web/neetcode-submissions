class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for i in strs:
            res.append(str(len(i)))
            res.append("#")
            res.append(i)

        return "".join(res) # 5#Hello5#World
                              #i
                              #jjjjjj
        

    def decode(self, s: str) -> List[str]:

        res = []
        i =0
        while i < len(s): # i = 0
            j = i # j = 0

            while s[j] != "#":
                j+=1 # j =1
            
            
            length = int(s[i:j]) # 5

            i=j+1 # 2
            j+=length+1 # 7

            res.append(s[i:j])

            i = j

        return res
            


        