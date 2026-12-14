from collections import Counter

class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        counts = Counter()
        for day in responses:
            counts.update(set(day))
        return min(counts.items(), key=lambda item: (-item[1], item[0]))[0]
        
        