"""1.<p>Create 'kirana_bill.py' with three lists of 8 grocery items: `items` 
(names), `prices` (₹ per unit, such as 49.5 or 112.75) and `qty` (1 to 5). 
Use `zip()` to loop through all three lists together and print each item with
 its line amount (price x quantity) rounded to 2 decimals with `round()`. 
 Hint: `zip(items, prices, qty)` gives one tuple per row. Constraint: 
 Do not use `range()` or indexes.</p>"""

"""2.<p>Extend 'kirana_bill.py' to add 5% GST on every line. Build a new list
 `line_totals` with a loop, where each GST-inclusive line amount is rounded 
 to 2 decimals, and print the bill total and the total GST. Hint: Round each 
 line before adding it to the total, so that the printed lines add up to the 
 printed total.</p>"""

"""3.<p>Add a 'Top 3 costliest items' section to 'kirana_bill.py'. Combine 
`line_totals` and `items` with `zip()` into a list of (amount, name) tuples, 
order it from highest to lowest with `sorted()` and `reverse=True`, and 
print the first three. Hint: Tuples are compared from the first element, 
so the amount must come first. Constraint: Do not use the `key` argument.</p>"""


"""4.<p>Finish 'kirana_bill.py' by building a list `premium_items` with the 
names of items priced above ₹100, arranging it A to Z with `.sort()`, and 
printing it under 'Premium items'. Make sure at least 3 of your items cost
more than ₹100. Run the whole program and paste the output as a comment at 
the end of the file. Hint: `.sort()` returns None, so write 
`premium_items.sort()` on its own line.</p>"""

items = [
    "Basmati Rice",
    "Toor Dal",
    "Sunflower Oil",
    "Whole Wheat Atta",
    "Sugar",
    "Tea Powder",
    "Turmeric Powder",
    "Poha",
]

prices = [88.5, 142.0, 112.75, 49.5, 44.0, 165.25, 62.5, 54.0]

qty = [2, 1, 2, 5, 3, 1, 2, 4]

gst_rate = 0.05
line_totals = []
subtotal = 0.0
bill_total = 0.0
total_gst = 0.0

print(f"{'Item':<18} {'Qty':>3} {'Price':>8} {'Base':>8} {'GST':>7} {'Total':>9}")
print("-" * 59)

for item, price, quantity in zip(items, prices, qty):
    base_amount = round(price * quantity, 2)
    gst_amount = round(base_amount * gst_rate, 2)
    line_total = round(base_amount + gst_amount, 2)
    line_totals.append(line_total)
    subtotal = round(subtotal + base_amount, 2)
    total_gst = round(total_gst + gst_amount, 2)
    bill_total = round(bill_total + line_total, 2)
    print(f"{item:<18} {quantity:>3} {price:>8.2f} {base_amount:>8.2f} {gst_amount:>7.2f} {line_total:>9.2f}")

print("-" * 59)
print(f"{'Subtotal':<49} {subtotal:>9.2f}")
print(f"{'Total GST (5%)':<49} {total_gst:>9.2f}")
print(f"{'Bill Total':<49} {bill_total:>9.2f}")

ranked_items = sorted(list(zip(line_totals, items)), reverse=True)

print("\nTop 3 costliest items")
print("-" * 32)
for amount, name in ranked_items[:3]:
    print(f"{name:<20} {amount:>10.2f}")

premium_items = []
for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)

premium_items.sort()

print("\nPremium items")
print("-" * 20)
for name in premium_items:
    print(name)
