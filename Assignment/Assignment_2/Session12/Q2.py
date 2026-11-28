def gst_amount(price, rate=18):
    return price * rate / 100


def cart_total(inventory, cart):
    total = 0.0
    for item_name, qty_bought in cart.items():
        if item_name in inventory:
            unit_price = inventory[item_name]["price"]
            line_subtotal = unit_price * qty_bought
            line_total = line_subtotal + gst_amount(line_subtotal)
            total += line_total
        else:
            print(f"Item '{item_name}' is not in inventory. Skipping.")
    return round(total, 2)