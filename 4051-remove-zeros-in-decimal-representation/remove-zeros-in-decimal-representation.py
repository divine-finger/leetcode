class Solution:
    def removeZeros(self, n: int) -> int:
        re=''
        r=list(str(n))
        for x in r:
            if x!='0':
                re+=x
        return int(re)