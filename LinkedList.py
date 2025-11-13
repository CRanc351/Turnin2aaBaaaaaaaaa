# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 11-10-2025
# Description: The link lists function Uses recursion to go through a bunch of integers stored in nodes. This function
# either edits the order by adding/removing nodes from the list of nodes or reading and interpreting the structure.
# I.E changing the linked list to a python list or searching for a specific value in the list.
class Node:
    """
    A simple class to represent a node in a linked list.
    It holds attributes of data and a reference to the next node.
    """

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


# When a new node is created, we store the data and the pointer is actually set to none since it is not linked to the list
# There is no assumed order with the rest of the node values we already have.

class LinkedList:
    """
    A class representing a singly linked list with recursive methods.
    The head data member is private (_head).
    """

    # We then use the recursive add method to add this isolated node value into the node values we already have.

    def __init__(self):
        # The head must be private, this is where we start our check of the list. This is the lowest value
        # and it continues the check across all values
        # until it reaches the appropriate spot where the new node value should be, i.e the base case.
        self._head = None

    def get_head(self):
        """The point at which we start the recursive check, the first value in our list."""
        return self._head

    # --- Helper Functions Recursion ---

    def _rec_add_helper(self, current_node, new_data):
        """ finds the end of the list (our base case)."""
        if current_node is None:
            # This would be the base case since we have no more nodes to go through.
            return Node(new_data)

        # First we begin with the Recursive Step, we Call the helper on the next node. We then assign the result
        # to the current node's 'next' pointer. It then reconstructs the list on the way back up the call stack
        # when we return current_node.
        current_node.next = self._rec_add_helper(current_node.next, new_data)
        return current_node  # Return the current node up the stack

    def _rec_remove_helper(self, current_node, value_to_remove):
        """
        Recursive method to remove the chosen node from the list.
        """
        # Each node points to it's subsequent node in the list, recursion removes them.
        # By removing their pointers or editing them in a way that skips the subsequent node.
        # Each part of the code tracks the current node to see if that node is still in the list. If it is, we remove it.
        if current_node is None:
            # Value not found or end of list reached
            return None

        if current_node.data == value_to_remove:
            # Found the node to remove, return its next node to skip it
            return current_node.next

        # Recursion on the next node, so not the one we're looking to get rid of
        # but the one immediately following it. and we update the current node's 'next' pointer to skip it.
        current_node.next = self._rec_remove_helper(current_node.next, value_to_remove)
        return current_node

    def _rec_contains_helper(self, current_node, value_to_find):
        """Helper for recursive contains."""
        # This part functions as a sort of loop, it keeps calling itself on the next node i.e current_node.next until
        # We hit none on our nodes and the recursive function stops since our base case is met. Once we get the false
        # value it actually goes all the way back up our call stack to whatever method we used, in this case the contains
        # command.
        if current_node is None:
            return False
        if current_node.data == value_to_find:
            return True
        return self._rec_contains_helper(current_node.next, value_to_find)

    def _rec_insert_helper(self, current_node, new_data, index, current_index=0):
        """
        Recursive method to insert the chosen node at the given index.
        """
        if index < 0:
            return current_node  # Index is invalid since we can't technically have a negative index value. Our index
        # values begin at 0.

        # Base Case 1: Insertion point reached (at or past the end of the list). Past in the case of current node being
        # none and the end of the list if it equals index. If it does we just append the new node to the end of the list.
        # If the index is too large, we simply cannot insert it and return none. This function just handles two insertion
        # cases for our linked list.
        if current_node is None or current_index == index:
            if current_index == index:
                # Insert here. The new node's 'next' pointer points to the current node.
                return Node(new_data, current_node)
            else:
                # Base Case 2: Whatever given index is too large. Returns the end of the sublist which in this case
                # is none without insertion of the node into the linked list.
                return current_node  # Returns None

        # Recursive Step
        # Assign the result back to the current node's 'next' pointer.
        current_node.next = self._rec_insert_helper(
            current_node.next, new_data, index, current_index + 1
        )
        return current_node

    def _rec_reverse_helper(self, current_node, previous_node=None):
        """
       Recursively reverses the list and ensures the next pointers for each node are also backward.
        """
        if current_node is None:
            # Tells the reversal when to stop because if the current_node is none we're no longer on the list, we've
            # gone past the end of it. This previous end is now the head since we reversed the list. So we return
            # previous_node and treat it as the head.
            return previous_node

        # Save the next node before modifying the pointer link. A linked list can move forward because of the pointers
        # between each node which directs the list forward.
        next_node_to_process = current_node.next

        # Reverse the link: We then change next to point backward and reverse the list. We need to make sure the forward
        # link is saved before we reverse it because it makes it easier for the function to find the rest of the list.
        # If we didn't, it would be impossible, and we'd actually lose the rest of the list.
        current_node.next = previous_node

        # Recursive: move one step forward, with current_node as the new previous_node
        return self._rec_reverse_helper(next_node_to_process, current_node)

    def _rec_to_plain_list_helper(self, current_node, result_list=None):
        """Helper for recursive to_plain_list: collects data into a list."""
        # Creates new list, starts empty as indicated by empty brackets. Creates the python list every single time
        # and since it's not mutable, we make sure the list starts empty every single time it's called.
        if result_list is None:
            result_list = []

        if current_node is None:
            return result_list
        # Base case for the recursive function. It stops the recursive function and returns a standard python list
        # of the node list. i.e the result list.
        # We check and make sure we have moved one past the last node so we have no current
        # node. Since the linked list is linked together, the final list is passed back up each of the nodes
        # (The call stack) and then
        # to the non-recursive part where the result_list is reported. The data pulled from current_node.data.
        #  Then appended to result_list. Notably this takes place before the base case otherwise we would have no data
        # to report because none would have no data.
        result_list.append(current_node.data)

        # Recursion and return the accumulated list regular list which is now just a simple python list not a linked_list.
        return self._rec_to_plain_list_helper(current_node.next, result_list)

    # --- Public Recursive Methods ---

    def add(self, new_data):
        """Adds a new node to the end of the list."""
        # The helper handles the empty list case by returning the new head because the new data we add to the list
        # becomes the new head. But only if the list is empty, otherwise it's just appended to the end.
        self._head = self._rec_add_helper(self._head, new_data)

    def remove(self, value_to_remove):
        """
        Recursively removes the first node with the specified value.
        Updates self._head if the head node is the one removed.
        """
        # The helper handles the removal of the head node by returning the new designated head.
        self._head = self._rec_remove_helper(self._head, value_to_remove)

    def contains(self, value_to_find):
        """Checks if the given value exists in the list using recursion."""
        return self._rec_contains_helper(self._head, value_to_find)
        # Checks if value exists in the linked list, contains_helper preforms the search of the list beginning at the
        # head and continuing until it is found.

    def insert(self, new_data, index):
        """
        Uses recursion to insert some given node at the desired index. If the index is 0, it inserts itself at the head.
        If index is greater than the list length, it appends it to the end of the list.
        """
        # Gives us ways to define out of bounds indexes, zero indexes and everything in between when we try to insert
        # new index values into the linked list.
        self._head = self._rec_insert_helper(self._head, new_data, index)

    def reverse(self):
        """
        Reverse order of the nodes of the list by editing the pointers as we did earlier. In this case, we reverse
        the head of the list.
        """
        # The helper returns the new head of the reversed list.
        self._head = self._rec_reverse_helper(self._head)

    def to_plain_list(self):
        """
        Converts the linked list into a regular python list. Again begins at the head of the list as indicated
        by self.head. Goes through every single node and adds it to a list.
         Return then passes back the list as a regular old python list.
        """
        return self._rec_to_plain_list_helper(self._head)