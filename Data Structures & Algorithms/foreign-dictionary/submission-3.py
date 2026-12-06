
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        # Build an adjacency list with an empty set for every character
        adj = {}

        for i in words:
            for j in i:
                adj[j] = set()

        # Track how many incoming edges each character has
        indegree = {}

        for i in adj:
            indegree[i] = 0

        # Compare adjacent words to find the character ordering
        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]

            minLen = min(len(w1), len(w2))

            # Invalid case: longer word comes before its own prefix
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            # Find the first character that differs
            for j in range(minLen):
                if w1[j] != w2[j]:

                    # Avoid adding duplicate edges
                    if w2[j] not in adj[w1[j]]:
                        adj[w1[j]].add(w2[j])

                        # Increase the incoming edge count
                        indegree[w2[j]] += 1

                    # Only the first difference determines the order
                    break

        # Start BFS with characters that have no prerequisites
        q = deque()
        res = []

        for i in indegree:
            if indegree[i] == 0:
                q.append(i)

        # Process characters in topological order
        while q:
            char = q.popleft()
            res.append(char)

            # Visit every neighbor of the current character
            for i in adj[char]:
                # Remove the prerequisite we just processed
                indegree[i] -= 1

                # If no prerequisites remain, this character is ready
                if indegree[i] == 0:
                    q.append(i)

        # If we couldn't process every character, there is a cycle
        if len(indegree) != len(res):
            return ""

        # Convert the character list into a string
        return "".join(res)
