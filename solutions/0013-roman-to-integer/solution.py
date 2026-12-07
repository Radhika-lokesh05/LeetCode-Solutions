1class Solution:
2    def romanToInt(self, s: str) -> int:
3        val={
4            'I':1,
5            'V':5,
6            'X':10,
7            'L':50,
8            'C':100,
9            'D':500,
10            'M':1000
11
12        }
13        a=0
14        for i in range(len(s)):
15            if i+1<len(s) and val[s[i]]<val[s[i+1]]:
16                a-=val[s[i]]
17            
18            else:
19                a+=val[s[i]]
20        return a