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
            if temp.val==c and temp.next is not None:
                temp.val = temp.next.val
                temp.next= temp.next.next
                continue
            elif temp.val==c and temp.next is None:
                prev.next= None
            if temp.next is not None:
                prev = temp
                temp=temp.next
            else:
                break
        return dummy.next