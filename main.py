class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Linkedlist:
    def __init__(self, head=None):
        self.head = head
        self.size = 0

    def get_size(self):
        return self.size

    def add(self, val):
        next_node = Node(val, self.head)
        self.head = next_node
        self.size += 1

    def remove(self, val):
        this_node = self.head
        prev_node = None
        while this_node:
            if this_node.val == val:
                if prev_node:
                    prev_node.next = this_node.next
                else:
                    self.head = this_node.next
                self.size -= 1
                return True
            else:
                prev_node = this_node
                this_node = this_node.next
        return False

    def find(self, val):
        this_node = self.head
        while this_node:
            if this_node.val == val:
                return this_node.val
            else:
                this_node = this_node.next
        return None


class Solution:
    def mergelists(self, list1: Node(), list2: Node()) -> Node():
        curr1 = list1
        curr2 = list2
        prev = None
        while curr1 and curr2:
            if curr1.val <= curr2.val:
                if not prev:
                    merged = curr1
                    prev = curr1
                    curr1 = curr1.next
                else:
                    prev.next = curr1
                    prev = curr1
                    curr1 = curr1.next
            else:
                if not prev:
                    merged = curr2
                    prev = curr2
                    curr2 = curr2.next
                else:
                    prev.next = curr2
                    prev = curr2
                    curr2 = curr2.next
        if curr1 == None:
            if prev == None:
                return curr2
            prev.next = curr2
        else:
            if prev == None:
                return curr1
            prev.next = curr1
        return merged


class Better:
    def mergeTwoLists(self, list1, list2):
        head = dummy = Node()
        while list1 and list2:
            if list1 <= list2:
                dummy.next = list1
                list1 = list1.next
            else:
                dummy.next = list2
                list2 = list2.next
            dummy = dummy.next
        dummy.next = list1 or list2
        merged = head.next
        return merged


list1 = Node(1)
n1 = Node(3)
n2 = Node(5)
list1.next = n1
n1.next = n2

list2 = Node(2)
n3 = Node(4)
n4 = Node(6)
list2.next = n3
n3.next = n4


# curr1 = list1
# while curr1:
#     print(curr1.val)
#     curr1 = curr1.next

# S = Solution()
# m = S.mergelists(list1, list2)

# curr = m
# while curr:
#     print(curr.val)
#     curr = curr.next
