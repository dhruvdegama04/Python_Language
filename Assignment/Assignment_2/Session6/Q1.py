"""
1.<p>Create 'tuition_fee_book.py' with two lists of 8 entries for a fictional 
tuition class: `students` (names) and `fees` (monthly fee in ₹, between 800 
and 2,500). Use `zip()` to convert them into a dictionary named `fee_book`, 
then loop with `items()` and print one 'name: ₹fee' line per student.</p>

2.<p>Add a list `status` of 8 strings, each 'Paid' or 'Pending', to 
'tuition_fee_book.py'. Build a dictionary `paid_status` from `students` and 
`status` using a for loop with `range(len(students))` instead of `zip()`. 
Then print the names of all students whose status is 'Pending'. Hint: 
Add each pair with `paid_status[students[i]] = status[i]`.</p>

3.<p>Combine the two dictionaries in 'tuition_fee_book.py' into one nested 
dictionary `ledger`, where each student maps to {'fee': ..., 'status': ...}. 
Build it with a loop over `fee_book.items()`. Print the total pending amount 
in ₹ and the number of students who have paid.</p>

4.<p>Finish 'tuition_fee_book.py' with a function `lists_to_dict(keys, values)` 
that returns the dictionary, but prints 'Lists differ in length' and returns 
an empty dictionary when the two lists have different lengths. Use it for 
`ledger`. Test with your 8 names and 8 fees, and with 8 names and 7 fees. 
Paste both outputs as a comment at the end of the file. Hint: `len()` 
works on lists.</p>"""

students = [
    "Aarav Patel",
    "Diya Sharma",
    "Rohan Verma",
    "Ananya Iyer",
    "Kabir Mehta",
    "Meera Nair",
    "Vivaan Joshi",
    "Kavya Desai",
]

fees = [1200, 1500, 950, 2000, 1800, 850, 2400, 1100]

fee_book = dict(zip(students, fees))

for name, fee in fee_book.items():
    print(f"{name}: ₹{fee}")

status = [
    "Paid",
    "Pending",
    "Paid",
    "Pending",
    "Paid",
    "Pending",
    "Paid",
    "Pending",
]

paid_status = {}
for i in range(len(students)):
    paid_status[students[i]] = status[i]

print("\nStudents with Pending status:")
for name, state in paid_status.items():
    if state == "Pending":
        print(name)

ledger = {}
for name, fee in fee_book.items():
    ledger[name] = {
        "fee": fee,
        "status": paid_status[name],
    }

total_pending = sum(
    record["fee"] for record in ledger.values() if record["status"] == "Pending"
)
paid_count = sum(
    1 for record in ledger.values() if record["status"] == "Paid"
)

print(f"\nTotal pending amount: ₹{total_pending}")
print(f"Number of students who have paid: {paid_count}")


def lists_to_dict(keys, values):
    if len(keys) != len(values):
        print("Lists differ in length")
        return {}
    return dict(zip(keys, values))


ledger_from_fn = lists_to_dict(students, [ledger[name] for name in students])

print("\nTest 1 (8 names and 8 fees):")
print(lists_to_dict(students, fees))

print("\nTest 2 (8 names and 7 fees):")
print(lists_to_dict(students, fees[:7]))