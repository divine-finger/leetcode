class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        l=[]
        l2=[]
        r=r2=""
        for x,y in zip(s1,s2):
            if x!=y:
                r+=x
                r2+=y
            elif x==y and r!="":
                l=[r,r2]
                l2.append(l)
                r=r2=""
                l=[]
        if r!="":
            l2.append([r,r2])
        return l2