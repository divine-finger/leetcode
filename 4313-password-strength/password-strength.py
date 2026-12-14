class Solution:
    def passwordStrength(self, password: str) -> int:
        c=0
        for x in set(password):
            if x.isalpha():
                if x.islower():
                    c+=1
                else:
                    c+=2
            elif x.isdigit():
                c+=3
            else:
                c+=5
        return c