class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        chars = list(currentState)
        result = []
        for i in range(len(chars)-1):
            if chars[i] == chars[i+1] == '+':
                chars[i] = chars[i+1] = '-'
                result.append("".join(chars))
                chars[i] = chars[i+1] = '+'
        return result
