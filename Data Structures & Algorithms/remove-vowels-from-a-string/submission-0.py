class Solution:
    def removeVowels(self, s: str) -> str:
        return re.sub(r'[aeiou]', '', s)
