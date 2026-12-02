1class Solution:
2    def checkPerfectNumber(self, n: int) -> bool:
3        if n<=1:
4            return False
5        s=1
6        for i in range(2,int(n**0.5)+1):
7            if n%i==0:
8                s+=i
9                s+=n//i
10        return s==n
11
12        
13