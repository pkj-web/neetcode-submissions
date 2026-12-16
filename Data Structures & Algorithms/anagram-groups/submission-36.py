class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:


        defaultdictlist = defaultdict(list) # { : []}

        for i in strs: # act
            charFreq = [0] * 26 # for each word we make a new charFREQ
            for j in i: # "a" "c" "t"
                charFreq[ord(j)-ord("a")] += 1 # update the char array for each letter with a +=1 using ord function

            defaultdictlist[tuple(charFreq)].append(i)
            # defaultdictlist = { ([0,0,1,0,0,0,1..]) : ["act"] }

        return list(defaultdictlist.values())

                
        