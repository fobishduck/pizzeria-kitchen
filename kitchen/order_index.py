"""Week 15: a toy hash map from order_id to Order."""

from kitchen.orders import Order

# class OrderIndex:
#     """Version 1: one slot per bucket."""

#     def __init__(self, bucket_count: int = 8) -> None:
#         self.slots: list[Order | None] = [None] * bucket_count

#     def bucket_for(self, order_id: int) -> int:
#         return hash(order_id) % len(self.slots)

#     def put(self, order: Order) -> None:
#         index = self.bucket_for(order.order_id)
#         print(f"order {order.order_id} -> bucket {index}")
#         self.slots[index] = order

#     def get(self, order_id: int) -> Order | None:
#         order = self.slots[self.bucket_for(order_id)]
#         if order is not None and order.order_id == order_id:
#             return order
#         return None

Chain = list[tuple[int, Order]]  # One bucket: (order_id, order) pairs.


class OrderIndex:
    """Each bucket holds a chain, so colliding orders can share a bucket."""

    def __init__(self, bucket_count: int = 8) -> None:
        # Watch out: [[]] * bucket_count would make every bucket the same list.
        self.buckets: list[Chain] = [[] for _ in range(bucket_count)]

    def bucket_for(self, order_id: int) -> int:
        return hash(order_id) % len(self.buckets)

    def put(self, order: Order) -> None:
        chain = self.buckets[self.bucket_for(order.order_id)]
        for i, (key, _) in enumerate(chain):
            if key == order.order_id:
                chain[i] = (order.order_id, order)  # Same id: replace it.
                return
        chain.append((order.order_id, order))  # New id: add to the chain.

    def get(self, order_id: int) -> Order | None:
        # Try it: find this id's chain, walk its (key, order) pairs,
        # and return the order whose key matches. Otherwise return None.
        chain = self.buckets[self.bucket_for(order_id)]
        for key, order in chain:
            if key == order_id:
                return order
        return None

    def longest_chain(self) -> int:
        return max(len(chain) for chain in self.buckets)
