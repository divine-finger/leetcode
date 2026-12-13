class Solution:
    def decryptMessage(self, s: str) -> str:
        s=s.split()
        l=[]
        for ss in s:
            t=ss.index('#')
            n=int(ss[t+1:])%26
            re=''
            for x in ss[:t]:
                r=ord(x)-n
                if r<=96:
                    re+=chr(r+26)
                else:
                    re+=chr(r)
            l.append(re)
        return " ".join(l)
