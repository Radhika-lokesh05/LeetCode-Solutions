1class Solution:
2    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
3        s=str(x)
4        p=0
5        for digits in s:
6            digits=int(digits)
7            p+=digits
8        if x%p==0:
9            return p
10        else:
11            return -1
12
13        