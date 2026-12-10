# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def reverseList(start: Optional[ListNode]) -> Optional[ListNode]:
            prev, curr = None, start
            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            return prev

        #reverse
        end = reverseList(head)
        curr = end

        # keep walking and deceremrnting n until n = 1. store prev = None. edge case n = 1
        prev = None
        if n == 1:
            end = end.next
        else:
            while (n > 1):
                prev, curr = curr, curr.next
                n -= 1
            #n = 1
            prev.next = curr.next
            

        # reverse again from prev
        newHead = reverseList(end)
        return newHead

        #return
        