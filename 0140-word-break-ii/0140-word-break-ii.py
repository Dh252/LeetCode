
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        memo = {}

        def solve(start):
            if start == len(s):
                return [""]

            if start in memo:
                return memo[start]

            ans = []

            for word in wordDict:
                if s.startswith(word, start):
                    for sub in solve(start + len(word)):
                        ans.append(word + (" " + sub if sub else ""))

            memo[start] = ans
            return ans

        return solve(0)
