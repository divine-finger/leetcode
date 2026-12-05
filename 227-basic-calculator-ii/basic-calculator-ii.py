class Solution:
    def calculate(self, s: str) -> int:
        prec = {"+": 1, "-": 1, "*": 2, "/": 2}
        nums = []
        ops = []
        num = 0
        has_num = False

        def apply_top():
            op = ops.pop()
            b = nums.pop()
            a = nums.pop()
            if op == "+":
                nums.append(a + b)
            elif op == "-":
                nums.append(a - b)
            elif op == "*":
                nums.append(a * b)
            elif op == "/":
                nums.append(int(a / b))  # truncate toward zero

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
                has_num = True
            elif ch in prec:
                if has_num:
                    nums.append(num)
                    num = 0
                    has_num = False
                while ops and prec[ops[-1]] >= prec[ch]:
                    apply_top()
                ops.append(ch)

        if has_num:
            nums.append(num)

        while ops:
            apply_top()

        return nums[0] if nums else 0