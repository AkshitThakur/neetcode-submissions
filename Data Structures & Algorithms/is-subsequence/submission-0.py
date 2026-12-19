class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        index = 0
        result = []
        for i in range(len(s)):
            while index < len(t):
                if s[i]==t[index]:
                    result.append(t[index])
                    index += 1
                    break 
                index += 1
        result = "".join(result)
        return s==result
        