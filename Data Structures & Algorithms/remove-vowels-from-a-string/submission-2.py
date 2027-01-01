class Solution:
    def removeVowels(self, s: str) -> str:
        def isVowel(char):
            return char=="u" or char=="o" or char=="i" or char=="e" or char=="a"
        result = []
        for char in s:
            if not isVowel(char):
                result.append(char)
        return "".join(result)
