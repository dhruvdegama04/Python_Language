from Q3 import add_item, low_stock, gst_amount, cart_total, shop_name

print(f"Welcome to {shop_name}")

inventory = {}
add_item(inventory, "Steel Hammer", 12, 250)
add_item(inventory, "Screwdriver Set", 3, 180)
add_item(inventory, "PVC Pipe", 25, 120)
add_item(inventory, "Measuring Tape", 5, 150)
add_item(inventory, "Wrench Spanner", 2, 320)
add_item(inventory, "Wood Screws Box", 18, 90)

print("Low-stock items:", low_stock(inventory))

valid_cart = {
    "Steel Hammer": 2,
    "PVC Pipe": 3,
    "Wood Screws Box": 1,
}
print(f"Valid cart total (with GST): ₹{cart_total(inventory, valid_cart)}")

mixed_cart = {
    "Measuring Tape": 2,
    "Electric Drill": 1,
    "Wrench Spanner": 1,
}
print(f"Mixed cart total (with GST): ₹{cart_total(inventory, mixed_cart)}")