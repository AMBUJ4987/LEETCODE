# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(float('inf'))
        dummy.next = head
        temp=head
        prev = dummy
        while temp:
            if prev.val == temp.val:
                prev.next=temp.next
                temp=temp.next
                continue
            prev=temp
            temp=temp.next
        return head