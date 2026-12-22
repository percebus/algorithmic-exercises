from problems.leetcode.easy.merge_two_sorted_lists.list_node import ListNode


def list_to_nodes(numbers: list[int]) -> ListNode | None:
    firstListNode = ListNode()
    currentListNode = firstListNode
    for number in numbers:
        currentListNode.next = ListNode()
        currentListNode = currentListNode.next
        currentListNode.val = number

    return firstListNode.next


def nodes_to_list(node: ListNode | None) -> list[int]:
    numbers: list[int] = []
    currentNode = node
    while currentNode:
        numbers.append(currentNode.val)
        currentNode = currentNode.next

    return numbers
