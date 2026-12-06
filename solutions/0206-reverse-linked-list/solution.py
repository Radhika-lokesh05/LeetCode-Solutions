1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def reverseList(self, head: ListNode | None) -> ListNode | None:
8        prev=None
9        curr=head
10        while curr!=None:
11            next=curr.next
12            curr.next=prev
13            prev=curr
14            curr=next
15        return prev