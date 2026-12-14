class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        result = []
        if len(currentState) < 2:
            return result

        for i in range(len(currentState)-1):
            if currentState[i:i+2] == '++':
                copy = currentState[:]
                copy = copy[:i] + '--' + copy[i+2:]
                result.append(copy)

        return result
