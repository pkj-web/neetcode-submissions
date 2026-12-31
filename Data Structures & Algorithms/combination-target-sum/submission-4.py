class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        curr = []

        def dfs(start, total):

            if total == target:
                res.append(curr.copy())
                return

            
            # Prune
            if total > target:
                return
            

            
            for i in range(start, len(candidates)):

                # Choose
                curr.append(candidates[i])

                # Explore
                dfs(i, total + candidates[i])

                # Undo
                curr.pop()

        dfs(0, 0)

        return res