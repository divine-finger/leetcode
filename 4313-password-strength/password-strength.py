class Solution:
    def passwordStrength(self, password: str) -> int:
        c=0
        for x in set(password):
            if x.islower():
                    c+=1
            elif x.isupper():
                    c+=2
            elif x.isdigit():
                c+=3
            else:
                c+=5
        return c