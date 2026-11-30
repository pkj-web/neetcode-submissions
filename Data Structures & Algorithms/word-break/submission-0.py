class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        # Step 4: Bottom-up implementation
        # +1 due to the empty end string base case in step 3
        dp = [False] * (len(s) + 1)


        # Step 1: Define the state
        # dp[i] = Can the remaining substring s[i:] be segmented
        #         into words found in wordDict?


        # Step 3: Base Case
        # If i reaches the end of the string, we've successfully
        # segmented the entire string, so the empty suffix is True.

        dp[len(s)] = True

        # Step 2: Choices (Recurrence)
        # At each starting position i, try every word in wordDict.
        # If a word matches s starting at index i, check whether
        # the remaining substring after that word can be segmented.
        # If both conditions are true, dp[i] = True.

        for i in range(len(s) - 1, -1, -1):
            for j in range(len(wordDict)):

                word = wordDict[j]

                if s[i:i + len(word)] == word and dp[i + len(word)]:
                    dp[i] = True
        return dp[0]
            