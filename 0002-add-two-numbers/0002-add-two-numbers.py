# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        x=[]
        y=[]
        while l1:
            x.append(str(l1.val))
            l1 = l1.next

        while l2:
            y.append(str(l2.val))
            l2 = l2.next 
        x.reverse()
        y.reverse()
        s1="".join(x)
        s2="".join(y)
        r=int(s1)+int(s2)
        z=list(str(r))
        z.reverse()
        head = ListNode(0)
        temp = head

        for i in z:
            temp.next = ListNode(int(i))
            temp = temp.next

        return head.next    

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna