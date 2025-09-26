# Definition of doubly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None, prev=None):
#         self.val = val
#         self.next = next
#         self.prev = prev

class Solution:
    def removeDuplicates(self, head):
        curr = head
        while curr and curr.next:
            if curr.val == curr.next.val:    # check for duplicate
                nxt = curr.next
                curr.next = nxt.next
                if nxt.next:                 # fix prev pointer
                    nxt.next.prev = curr
            else:
                curr = curr.next             # move forward if no duplicate
        return head