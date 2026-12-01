1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        char_set=set()
4        left=0
5        right=0
6        max_p=0
7        while right<len(s):
8            while s[right] in char_set:
9                char_set.remove(s[left])
10                left+=1
11            char_set.add(s[right])
12            max_p=max(max_p,(right-left)+1)
13            right+=1
14        return max_p
15        
16
17
18
19        
20        
21        
22        
23        
24        
25        
26        
27        
28        
29        
30        
31        
32        
33        
34        
35        
36        
37        
38        
39        
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55        # char_set=set()
56        # left=0
57        # maximum=0
58        # for right in range(len(s)):
59        #     while s[right] in char_set:
60        #         char_set.remove(s[left])
61        #         left+=1
62        #     char_set.add(s[right])
63        #     maximum=max(right-left+1,maximum)
64        # return maximum
65
66        