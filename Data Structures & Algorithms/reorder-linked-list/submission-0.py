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
        prev, curr = None, head
        tail = curr
        lastIndex = -1
        while curr:
            parents[curr] = prev
            tail = curr
            lastIndex += 1
            prev = curr
            curr = curr.next
        beginningIndex = -1
        lastIndex += 1
        end = tail
        dummy = new = ListNode()
        nextInFront = head
        while beginningIndex + 1< lastIndex - 1:
                beginningIndex += 1
                lastIndex -= 1
                new.next = nextInFront
                nextInFront = nextInFront.next
                new = new.next
                new.next = end
                end = parents[end]
                new = new.next
        if beginningIndex + 1 == lastIndex - 1:
            new.next = nextInFront
            new = new.next
        new.next = None
        
            
        