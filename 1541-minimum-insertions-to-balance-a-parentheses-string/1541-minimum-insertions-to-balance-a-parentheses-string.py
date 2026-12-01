class Solution:
    def minInsertions(self, s):
        left = 0
        count = 0

        i = 0

        while i < len(s):
            if s[i] == '(':
                left += 1

            else:
                if i + 1 < len(s) and s[i + 1] == ')':
                    i += 1
                else:
                    count += 1

                if left > 0:
                    left -= 1
                else:
                    count += 1

            i += 1

        count += left * 2

        return count