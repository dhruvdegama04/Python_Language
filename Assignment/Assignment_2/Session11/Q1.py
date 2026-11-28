"""
1.<p>Create 'tiffin_delivery_desk.py' that uses `import math` and `math.sqrt()` 
to find the straight-line distance in km between a kitchen at (0, 0) and a 
customer at (x, y), where the user types x and y as whole numbers from 0 to 20. 
Print the distance rounded to 1 decimal, and 'Free delivery' when it is 5 km 
or less. Test with (3, 4), which must give 5.0, and with (12, 5).</p>

2.<p>Extend 'tiffin_delivery_desk.py' to price an order. Ask for the number 
of tiffins (1 to 40) and print the bags needed (4 tiffins per bag, rounded up 
with `math.ceil()`), the free tiffins earned (1 for every 5 full tiffins, 
with `math.floor()`) and the delivery charge (₹10 per started km, using 
`math.ceil()` on the distance, ₹0 if free delivery).</p>

3.<p>Add `random.randint()` and `random.random()` to 'tiffin_delivery_desk.py'. 
Give every order an ID between 1000 and 9999, printed as 'TF-1234', and run a 
lucky draw: if `random.random()` is below 0.2, the order gets ₹50 off. Print 
the random value rounded to 2 decimals and whether the discount applied. 
Hint: `random.random()` returns a float from 0.0 up to, but not including, 1.0.</p>

4.<p>Finish 'tiffin_delivery_desk.py' with a loop that takes 3 orders and 
prints a bill for each: order ID, distance, bags, free tiffins, delivery 
charge, discount and total at ₹70 for each paid tiffin. Test with a customer 
at (3, 4) for 10 tiffins, at (12, 5) for 23 tiffins and at (0, 0) for 1 tiffin. 
Paste the outputs as a comment at the end of the file; the random parts will 
differ on every run.</p>"""

import math
import random

TIFFIN_PRICE = 70
FREE_DELIVERY_KM = 5.0
PER_BAG = 4
FREE_EVERY = 5
PER_KM_RATE = 10
DISCOUNT_AMOUNT = 50
DISCOUNT_THRESHOLD = 0.2


def straight_line_distance(x, y):
    return math.sqrt(x**2 + y**2)


def calculate_bill(x, y, tiffins):
    distance = straight_line_distance(x, y)
    free_delivery = distance <= FREE_DELIVERY_KM
    bags = math.ceil(tiffins / PER_BAG)
    free_tiffins = math.floor(tiffins / FREE_EVERY)
    paid_tiffins = tiffins - free_tiffins
    delivery_charge = 0 if free_delivery else math.ceil(distance) * PER_KM_RATE

    order_id = f"TF-{random.randint(1000, 9999)}"
    draw_roll = random.random()
    discount_applied = draw_roll < DISCOUNT_THRESHOLD
    discount = DISCOUNT_AMOUNT if discount_applied else 0

    subtotal = paid_tiffins * TIFFIN_PRICE + delivery_charge
    total = max(0, subtotal - discount)

    return {
        "order_id": order_id,
        "distance": round(distance, 1),
        "free_delivery": free_delivery,
        "bags": bags,
        "free_tiffins": free_tiffins,
        "delivery_charge": delivery_charge,
        "draw_roll": round(draw_roll, 2),
        "discount_applied": discount_applied,
        "discount": discount,
        "total": total,
    }


for order_num in range(1, 4):
    print(f"\n--- Order {order_num} ---")
    x = int(input("Enter customer x (0 to 20): "))
    y = int(input("Enter customer y (0 to 20): "))
    tiffins = int(input("Enter number of tiffins (1 to 40): "))

    bill = calculate_bill(x, y, tiffins)

    print(f"Order ID: {bill['order_id']}")
    print(f"Distance: {bill['distance']} km")
    if bill["free_delivery"]:
        print("Free delivery")
    print(f"Bags needed: {bill['bags']}")
    print(f"Free tiffins earned: {bill['free_tiffins']}")
    print(f"Delivery charge: ₹{bill['delivery_charge']}")
    print(f"Lucky draw roll: {bill['draw_roll']}")
    print(f"Discount applied: {'Yes' if bill['discount_applied'] else 'No'}")
    print(f"Discount: ₹{bill['discount']}")
    print(f"Total: ₹{bill['total']}")