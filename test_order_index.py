from kitchen.order_index import OrderIndex
from kitchen.orders import make_orders

orders = make_orders(20)
index = OrderIndex()

index.put(orders[0])
index.put(orders[8])

print(index.get(1000))
print(index.get(1008))
