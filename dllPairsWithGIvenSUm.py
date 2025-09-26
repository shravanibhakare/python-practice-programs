'''
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None
'''

class Solution:
    def findPairsWithGivenSum(self, head, target):
        def findTail(head):
            if head.next == None:
                return head
            curr = head
            while curr.next:
                curr = curr.next
            return curr
        # Your code goes here
        left = head
        right = findTail(head)
        ans = []
        while (left.val < right.val):
            s = left.val+right.val
            if s == target:
                ans.append([left.val,right.val])
                left = left.next
                right = right.prev
            elif(s > target):
                right = right.prev
            else:
                left = left.next

        return ans
    