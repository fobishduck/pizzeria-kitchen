"""Putting the kitchen's orders in order."""

from kitchen.orders import Order


def selection_sort_by_total(orders: list[Order]) -> tuple[list[Order], int]:
    """O(n^2). Returns (a new list sorted by total_cents, comparisons made)."""
    remaining = list(orders)
    result: list[Order] = []
    comparisons = 0
    while remaining:
        smallest = 0
        for i in range(1, len(remaining)):
            comparisons += 1
            if remaining[i].total_cents < remaining[smallest].total_cents:
                smallest = i
        result.append(remaining.pop(smallest))
    return result, comparisons


def quicksort_by_minute(orders: list[Order]) -> list[Order]:
    """Average O(n log n). Worst case O(n^2) when the pivot splits badly."""
    # Base Case: 0 or 1 orders are already sorted.
    if len(orders) < 2:
        return orders
    # Recursive Case: partition around the first order, then sort each side.
    # Watch out: orders[1:] leaves the pivot out; <= keeps equal minutes.
    pivot = orders[0]
    earlier = [order for order in orders[1:] if order.minute <= pivot.minute]
    later = [order for order in orders[1:] if order.minute > pivot.minute]
    # Watch out: [pivot] is a list; a bare Order can't be joined with +.
    return quicksort_by_minute(earlier) + [pivot] + quicksort_by_minute(later)


def quicksort_depth(orders: list[Order]) -> int:
    """How many levels deep quicksort_by_minute recurses on this list."""
    if len(orders) < 2:
        return 0
    pivot = orders[0]
    earlier = [order for order in orders[1:] if order.minute <= pivot.minute]
    later = [order for order in orders[1:] if order.minute > pivot.minute]
    return 1 + max(quicksort_depth(earlier), quicksort_depth(later))


def priciest_order(orders: list[Order], low: int, high: int) -> Order:
    """Divide and conquer over orders[low..high]. Needs low <= high."""
    # Base Case: a range of one order is its own champion.
    if low == high:
        return orders[low]

    # Divide at the middle, conquer each half, then combine the two champions.
    # Watch out: the halves are low..middle and middle + 1..high, no overlap.
    middle = (low + high) // 2
    left_highest = priciest_order(orders, low, middle)
    right_highest = priciest_order(orders, middle + 1, high)
    # Try it: find the champion of the left half (low to middle),
    # the champion of the right half (middle + 1 to high),
    if left_highest.total_cents >= right_highest.total_cents:
        return left_highest
    else:
        return right_highest
    # and return whichever has the larger total_cents.
