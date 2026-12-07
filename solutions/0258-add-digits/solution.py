1class Solution:
2    def addDigits(self, num: int) -> int:
3        while num>9:
4            s=str(num)
5            p=0
6        
7            for digits in s:
8                p+=int(digits)
9            num=p
10        return num
11
12        