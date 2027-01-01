class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        result  = []
        i = currentState.find('++')
        while i != -1:
            result.append(currentState[:i] + '--' + currentState[i+2:])
            i = currentState.find('++', i+1)
        return result
