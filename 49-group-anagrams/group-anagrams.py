from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        for x in strs:
            c = "".join(sorted(x))
            d[c].append(x)
        l = list(d.values())
        return l