class Solution:
    def removeVowels(self, s: str) -> str:
        vowels = set("aeiou")
        result = []
        for char in s:
            if char not in vowels:
                result.append(char)
        return "".join(result)
