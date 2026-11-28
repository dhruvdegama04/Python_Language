"""
1.<p>Create 'society_register.py' with a function `add_flat(register, wing, 
flat, owner, due)` that stores {'owner': owner, 'due': due} at `register[wing]
[flat]`, creating the wing's inner dictionary only if the wing is new. Use a 
while loop that asks for these details, ends when the wing is entered as 
'done', and builds `register` for a fictional society. Test with 6 flats in 
at least 2 wings. Hint: `if wing not in register: register[wing] = {}`.</p>

2.<p>Add a function `record_payment(register, wing, flat, month, amount)` to 
'society_register.py' that creates a 'payments' dictionary inside the flat's 
dictionary on the first payment, then stores month: amount in it. Print 'Flat 
not found' for an unknown wing or flat. Record 5 payments, including two months 
for one flat and one for a flat that does not exist. Constraint: Do not use try/except.</p>

3.<p>Finish 'society_register.py' with a report that loops through `register.items()` 
and the flats inside each wing. For every wing, print the flats, the total dues, 
the total paid and the outstanding amount, followed by the outstanding amount 
for the whole society. Run it on your 6 flats and 5 payments and paste the 
output as a comment at the end of the file. Hint: A flat with no payments 
yet has no 'payments' key, so check `'payments' in details` first.</p>"""

def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}
    register[wing][flat] = {
        "owner": owner,
        "due": due,
    }


def record_payment(register, wing, flat, month, amount):
    if wing not in register or flat not in register[wing]:
        print("Flat not found")
        return
    flat_record = register[wing][flat]
    if "payments" not in flat_record:
        flat_record["payments"] = {}
    flat_record["payments"][month] = amount


register = {}

while True:
    wing = input("Enter wing (or 'done' to finish): ").strip()
    if wing.lower() == "done":
        break
    flat = input("Enter flat number: ").strip()
    owner = input("Enter owner name: ").strip()
    due = float(input("Enter due amount (₹): "))
    add_flat(register, wing, flat, owner, due)

record_payment(register, "A", "101", "October", 1500)
record_payment(register, "A", "101", "November", 1500)
record_payment(register, "A", "102", "November", 1200)
record_payment(register, "B", "201", "November", 2000)
record_payment(register, "C", "999", "November", 1000)

society_outstanding = 0.0

print("\n--- Society Dues & Payments Report ---")
for wing, flats in register.items():
    wing_dues = 0.0
    wing_paid = 0.0
    print(f"\nWing {wing}:")
    for flat, details in flats.items():
        due = details["due"]
        paid = sum(details["payments"].values()) if "payments" in details else 0.0
        wing_dues += due
        wing_paid += paid
        print(f"  Flat {flat} ({details['owner']}): Due ₹{due}, Paid ₹{paid}")
    wing_outstanding = wing_dues - wing_paid
    society_outstanding += wing_outstanding
    print(f"  Total Dues: ₹{wing_dues}")
    print(f"  Total Paid: ₹{wing_paid}")
    print(f"  Outstanding Amount: ₹{wing_outstanding}")

print(f"\nWhole Society Outstanding Amount: ₹{society_outstanding}")