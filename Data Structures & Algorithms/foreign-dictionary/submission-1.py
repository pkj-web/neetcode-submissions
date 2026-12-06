class Solution:
    def foreignDictionary(self, words: List[str]) -> str:


        adj = {


        }

        for i in words:
            for j in i:


                adj[j] = set()

        indegree = {}

        for i in adj:
            indegree[i] = 0

        print(adj)
        print(indegree)


        for i in range(len(words)-1):
            w1 = words[i]
            w2=words[i+1]

            minLen = min(len(w1),len(w2))

            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            
            for j in range(minLen):

                if w1[j] != w2[j]:

                    if w2[j] not in adj[w1[j]]:

                        adj[w1[j]].add(w2[j])
                        indegree[w2[j]] +=1


                    break

        q = deque()
        res = []
        print(adj)
        print(indegree)
        for i in indegree:
            if indegree[i]==0:
                q.append(i)
            
        
        # q [h,], res =[h,]
        while q:
            char = q.popleft()
            res.append(char)
            
            for i in adj[char]:
                indegree[i] -=1

                if indegree[i]==0:
                    q.append(i)


        if len(indegree) != len(res):
            return ""

        return "".join(res)


        
        