# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        mid = self.mid(head)
        l = self.sortList(head)
        r = self.sortList(mid)
        return self.join(l,r)


    def join(self, l, r):
        start = curr = ListNode()
        while l and r:
            if l.val < r.val:
                curr.next = l
                l = l.next
            else:
                curr.next = r
                r = r.next
            curr = curr.next
        if l:
            curr.next = l
        else:
            curr.next = r
        return start.next
    
    def mid(self, head):
        slow = None
        fast = head
        while fast and fast.next:
            slow = slow.next if slow else head
            fast = fast.next.next
        save = slow.next
        slow.next = None
        return save 