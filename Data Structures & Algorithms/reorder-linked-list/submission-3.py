# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

#0, 1 #0, 1, 2
# front is 0 to < n // 2, back of list is n //2 <= i < n
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        # find starting of second half through slow and fast pointers
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        #reverse starting from slow.next
        def reverseList(start: ListNode) -> ListNode:
            prev, curr = None, start
            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            return prev

        #keep merging front and reversed in order until one reaches null
        front, back = head, reverseList(second)
        while front and back:
            tempF = front.next
            tempB = back.next

            front.next = back
            back.next = tempF

            front = tempF
            back = tempB
        
        if front:
            front.next = None

        