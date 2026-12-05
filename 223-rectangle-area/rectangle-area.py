class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        xinside = yinside = True
        r1l = ax2 - ax1
        r2l = bx2 - bx1
        r1h = ay2 - ay1
        r2h = by2 - by1
        rx1 = ry1 = rx2 = ry2 = 0

        if (by2 > ay2 and by1 < ay1) or (by2 < ay2 and by1 > ay1) or (by2 == ay2 and by1 == ay1):
            ry1 = max(ay1, by1)
            ry2 = min(ay2, by2)
        elif (by2 >= ay2 and by1 >= ay1) or (by2 <= ay2 and by1 <= ay1):
            ry2 = min(ay2, by2)
            ry1 = max(ay1, by1)
            if ry2 <= ry1:
                yinside = False
        else:
            yinside = False

        if (bx2 > ax2 and bx1 < ax1) or (bx2 < ax2 and bx1 > ax1) or (bx2 == ax2 and bx1 == ax1):
            rx1 = max(ax1, bx1)
            rx2 = min(ax2, bx2)
        elif (bx2 >= ax2 and bx1 >= ax1) or (bx2 <= ax2 and bx1 <= ax1):
            rx2 = min(ax2, bx2)
            rx1 = max(ax1, bx1)
            if rx2 <= rx1:
                xinside = False
        else:
            xinside = False

        if xinside and yinside:
            return (r1l * r1h) + (r2h * r2l) - ((ry2 - ry1) * (rx2 - rx1))
        return (r1l * r1h) + (r2h * r2l)