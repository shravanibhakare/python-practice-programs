# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        # Helper function to reverse a linked list (standard 3-pointer method)
        def reverseLinkedList(head):
            prev = None
            curr = head
            while curr:
                nxt = curr.next          # save next node
                curr.next = prev         # reverse the pointer
                prev = curr              # move prev forward
                curr = nxt               # move curr forward
            return prev                   # new head after reversal

        # Helper to find the k-th node starting from 'curr'
        def getKthNode(curr, k):
            k -= 1                        # we already start at the 1st node
            while curr and k > 0:
                curr = curr.next           # move forward
                k -= 1
            return curr                    # returns kth node OR None if not enough nodes

        temp = head                       # pointer to traverse the list
        prevlast = None                   # keeps track of the last node of the previous reversed group

        # Process the linked list in groups of k
        while temp:
            # Find kth node from current group start
            kth = getKthNode(temp, k)

            # If fewer than k nodes remain → stop
            if not kth:
                if prevlast:              # connect last group to the remaining nodes
                    prevlast.next = temp
                break

            # Save the next group start
            nextNode = kth.next

            # Disconnect current group from the rest
            kth.next = None

            # Reverse the current group
            newHead = reverseLinkedList(temp)

            # If this group started at the head → update head
            if temp == head:
                head = newHead
            else:                         # else connect the previous group's last node
                prevlast.next = newHead

            # After reversal, 'temp' becomes the last node of this group
            prevlast = temp

            # Move to the next group
            temp = nextNode

        # Return the new head after all reversals
        return head
