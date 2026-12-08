class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        l=[str(x) for x in range(1,n+1)]
        for y,x in enumerate(l):
            x=int(x)
            if x%3==0:
                l[y]="Fizz"
            if x%5==0:
                l[y]="Buzz"
            if x%3==0 and x%5==0:
                l[y]="FizzBuzz"
        return l