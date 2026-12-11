class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"

        d = {
            "1": "One", "2": "Two", "3": "Three", "4": "Four", "5": "Five",
            "6": "Six", "7": "Seven", "8": "Eight", "9": "Nine", "10": "Ten",
            "11": "Eleven", "12": "Twelve", "13": "Thirteen", "14": "Fourteen",
            "15": "Fifteen", "16": "Sixteen", "17": "Seventeen", "18": "Eighteen",
            "19": "Nineteen", "20": "Twenty", "30": "Thirty", "40": "Forty",
            "50": "Fifty", "60": "Sixty", "70": "Seventy", "80": "Eighty", "90": "Ninety"
        }
        t = {0: "", 1: "Thousand", 2: "Million", 3: "Billion"}

        re = ""
        rep = []
        g = str(num)
        c = len(g) % 3
        l = []
        if c != 0:
            l.append(g[:c])
        g = g[c:]
        l1 = [g[x:x + 3] for x in range(0, len(g), 3)]
        l.extend(l1)

        for y, x in enumerate(l[::-1]):
            if int(x) == 0:
                continue

            if len(x) == 1:
                re += d[x[0]] + " "
            elif len(x) == 2:
                if x[0] != "0":
                    if x[0] == "1":
                        re += d[x[0:]] + " "
                    else:
                        re += d[x[0] + "0"] + " "
                        if x[1] != "0":
                            re += d[x[1]] + " "
                elif x[1] != "0":
                    re += d[x[1]] + " "
            else:
                if x[0] != "0":
                    re += d[x[0]] + " Hundred "
                if x[1] != "0":
                    if x[1] == "1":
                        re += d[x[1:]] + " "
                    else:
                        re += d[x[1] + "0"] + " "
                        if x[2] != "0":
                            re += d[x[2]] + " "
                elif x[2] != "0":
                    re += d[x[2]] + " "

            if t[y] != "":
                re += t[y]

            rep.insert(0, re.strip())
            re = ""

        return " ".join(rep)