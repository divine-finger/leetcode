class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if str(num)[-1] in[2,3,7,8] or num<=0:
            return False
        odd = 1
        while num > 0:
            num -= odd
            odd += 2
        return num == 0