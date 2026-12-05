class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # --- ADDED BASE CASES ---
        if not list1:
            return list2  # If list1 is empty, just append the rest of list2
        if not list2:
            return list1  # If list2 is empty, just append the rest of list1
        # ------------------------

        # Your original comparison logic (now completely safe from NoneType errors)
        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2