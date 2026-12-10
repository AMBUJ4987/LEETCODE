# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(float('-inf'))
        dummy.next = head
        temp = head
        while temp:
            if temp.val == dummy.val:
                dummy.next=temp.next
                temp = temp.next
                continue
            temp = temp.next
            dummy = dummy.next
        return head