class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        r=int(str(n)[::-1])
        s=0
        re=True
        n,r=min(n,r),max(n,r)
        if n<2:
            n=2
        for x in range(n,r+1):
            for y in range(2,int(x**0.5)+1):
                if x%y==0:
                    re=False
            if re:
                s+=x
            re=True
        return s
            
        