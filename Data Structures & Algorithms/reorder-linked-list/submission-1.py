# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        parents = {}
        curr = head
        prev = None
        n = 0
        while curr:
            parents[curr] = prev
            prev = curr
            curr = curr.next
            n += 1
        #prev is now tail
        dummy = ListNode()
        curr = dummy
        front, back = head, prev
        for _ in range(n//2):
            curr.next = front
            front = front.next

            curr = curr.next

            curr.next = back
            curr = curr.next
            back = parents[back]
        if n % 2 == 1:
            curr.next = front
            curr = curr.next
        curr.next = None


