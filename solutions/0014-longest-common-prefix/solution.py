1class Solution:
2    def longestCommonPrefix(self, s: list[str]) -> str:
3        a=s[0]
4        for i in range(len(a)):
5            for j in range(1,len(s)):
6                if i>=len(s[j]) or a[i]!=s[j][i]:
7                    return a[:i]
8        return a
9        