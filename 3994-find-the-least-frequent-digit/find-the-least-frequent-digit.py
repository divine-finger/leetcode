class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        d={}
        for x in set(str(n)):
            d[x]=str(n).count(x)
        l=[int(x) for x,y in d.items() if y==min(d.values())]
        return min(l)