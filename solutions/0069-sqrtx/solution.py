1
2
3class Solution:
4    def mySqrt(self, x: int) -> int:
5       i=0
6       while i*i<=x:
7        i+=1
8       return i-1
9