# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        if head == None:
            return
        c = val
        dummy = ListNode(0)
        dummy.next=head
        temp = head
        prev = dummy
        while temp:
            if prev.next.val==c and temp is not None:
                prev.next = temp.next
                temp=temp.next
                continue
            if temp.next is not None:
                prev = temp
                temp=temp.next
            else:
                break
        return dummy.next