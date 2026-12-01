orders = []

for i in range(5):
    order = input(f"enter order {i+1}: ")
    orders.append(order)

print(f"Original orders{orders}")

additional = input("enter additional order: ")
orders.append(additional)
print(f"Updated orders {orders}")
priority = input("enter priority order: ")
orders.insert(0,priority)
print(f"Updated orders {orders}")

search = input("search for an order: ")
if search in orders:
    first_index = orders.index(search)
    occurences = orders.count(search)

    print(f"number of occurences: {occurences}")
    print(f"First index: {first_index}")

cancel = input("enter order to cancel: ")
if cancel in orders:
    orders.remove(cancel)
    print(f"Updated orders: {orders}")
else:
    print("Order not found")

removed = orders.pop()
print(f"Last order removed: {removed}")

print("===== FINAL ORDER REPORT=====")
print(f"Orders: {orders}")
print(f"Total Remaining: {len(orders)}")
