class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        re=''
        if 9*n<s:
            return -1
        if s==0:
            return 0
        if s<=9:
            return s*10**(n-1) 
        re+="9"
        n-=1
        s-=9
        while n>0:
            n-=1
            if s<=9:
                return int(re+str(s)+'0'*n)
            re+='9'
            s-=9




            

