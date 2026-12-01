# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        a = []
        while list1:
            a.append(list1.val)
            list1 = list1.next

        b = []
        while list2:
            b.append(list2.val)
            list2 = list2.next

        result = []
        i,j = 0,0
        n,m = len(a),len(b)

        while i < n and j < m:
            if a[i] < b[j]:
                result.append(a[i])
                i += 1
            else:
                result.append(b[j])
                j += 1
        while i < n:
            result.append(a[i])
            i += 1
        while j < m:
            result.append(b[j])
            j += 1

        dummy = ListNode()          
        cur = dummy                 
        for x in result:        
            cur.next = ListNode(x)  
            cur = cur.next          
        return dummy.next
        