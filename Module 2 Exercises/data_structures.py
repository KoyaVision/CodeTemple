"""Module 2: Linked lists, stacks and queues. Run this file to test all three."""

from collections import deque


# Part 1 - Extend the linked list
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def delete(self, target):
        """Remove the first matching node and report whether it was found."""
        previous = None
        current = self.head

        while current is not None:
            if current.value == target:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                # If this was the only node, both head and tail are now None.
                if current is self.tail:
                    self.tail = previous
                return True

            previous = current
            current = current.next

        return False

    def length(self):
        """Count the nodes in O(n) time using O(1) extra space."""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

    def to_list(self):
        """Return the node values in their original order."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def display(self):
        current = self.head
        while current is not None:
            print(current.value, end=" -> ")
            current = current.next
        print("None")


# Part 2 - Stack: bracket validator
def is_balanced(text):
    """Check the nesting of (), [] and {} while ignoring other characters."""
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            # The most recent opening bracket must be the first one closed.
            if not stack or stack.pop() != pairs[char]:
                return False

    return not stack


# Part 3 - Queue: task processor
class TaskProcessor:
    def __init__(self):
        self.tasks = deque()

    def add_task(self, name):
        self.tasks.append(name)

    def process_next(self):
        """Remove and return the oldest pending task, or None if empty."""
        if not self.tasks:
            return None
        return self.tasks.popleft()


def test_linked_list():
    linked = LinkedList()
    for value in [10, 20, 30, 40, 50]:
        linked.insert_at_end(value)

    linked.display()
    print(linked.length())
    assert linked.length() == 5

    removed = linked.delete(30)
    linked.display()
    print(linked.to_list())
    assert removed is True
    assert linked.to_list() == [10, 20, 40, 50]
    assert linked.length() == 4
    assert linked.delete(99) is False

    # Only the first match should be removed, even when values repeat.
    linked.insert_at_end(10)
    assert linked.delete(10) is True
    assert linked.to_list() == [20, 40, 50, 10]


def test_brackets():
    cases = [
        ("()", True),
        ("({[]})", True),
        ("(]", False),
        ("([)]", False),
        ("hello (world)", True),
        ("(", False),
        ("]", False),
        ("", True),
    ]
    for text, expected in cases:
        result = is_balanced(text)
        print(f"{text!r}: {result}")
        assert result is expected


def test_task_processor():
    processor = TaskProcessor()
    assert processor.process_next() is None
    processor.add_task("Read order")
    processor.add_task("Check stock")
    first = processor.process_next()
    processor.add_task("Send confirmation")
    second = processor.process_next()
    third = processor.process_next()

    print(first, second, third, sep=" -> ")
    assert first == "Read order"
    assert second == "Check stock"
    assert third == "Send confirmation"
    assert processor.process_next() is None


if __name__ == "__main__":
    print("Part 1 - Linked list")
    test_linked_list()
    print("\nPart 2 - Bracket validator")
    test_brackets()
    print("\nPart 3 - Task processor")
    test_task_processor()
    print("\nAll three parts passed.")
