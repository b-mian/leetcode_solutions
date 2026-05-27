# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals, res, dummy = [], head, head
        while dummy:
            vals.append(dummy.val)
            dummy = dummy.next
        vals = vals[::-1]
        
        for v in vals:
            res.val = v
            res = res.next
        return head