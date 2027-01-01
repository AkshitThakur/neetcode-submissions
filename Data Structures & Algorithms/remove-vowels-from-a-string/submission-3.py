class Solution:
    def removeVowels(self, s: str) -> str:
        chars = list(s)
        j = 0
        for i in range(len(chars)):
            if chars[i] not in "aeiou":
                chars[j] = chars[i]
                j += 1
        return "".join(chars[:j])
