# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        str1, str2 = "", ""
        def compute_num_as_string(lst, string):
            ptr = lst
            while ptr:
                string += str(ptr.val)
                ptr = ptr.next
            return string[::-1]
        
        reversed_l1 = compute_num_as_string(l1, str1)
        reversed_l2 = compute_num_as_string(l2, str2)
        res_sum = str(int(reversed_l1) + int(reversed_l2))[::-1]
        res = ListNode(val=int(res_sum[0]))
        dummy = res
        for i in range(1, len(res_sum)):
            dummy.next = ListNode(val=int(res_sum[i]))
            dummy = dummy.next
        return res

        
        



