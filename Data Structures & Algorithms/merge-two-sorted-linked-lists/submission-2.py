# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None
        dummy = ListNode(0)
        newCurr = dummy
        curr1, curr2 = list1, list2
        while curr1 or curr2:
            if not curr1:
                newCurr.next = curr2
                break
            if not curr2:
                newCurr.next = curr1
                break
            if curr2.val < curr1.val:
                curr1, curr2 = curr2, curr1
            newCurr.next = ListNode(curr1.val)
            newCurr = newCurr.next
            curr1 = curr1.next
        return dummy.next
        