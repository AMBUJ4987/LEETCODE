# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp = head
        c=0
        while temp:
            c+=1
            temp=temp.next
        se = head
        e = 1
        c = (c//2)
        c+=1
        while e<c:
            head=head.next
            e+=1
        return head