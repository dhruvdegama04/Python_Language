"""1.<p>Create a file named 'gym_members.py' with a list called `members` 
holding 6 member records for a fictional gym in Ahmedabad. Each record is 
itself a list of mixed types: name (string), age (integer), city (string), 
monthly fee in ₹ (number) and active status (True or False). Print one line 
per member showing every field, reading each field by its index.</p>
"""
"""2.<p>Extend 'gym_members.py' to update values: raise the fee of every 
member from Ahmedabad by ₹200, mark one member inactive by changing the last 
field of their record, and change the city of another member to 'Rajkot'. 
Print the full list afterwards. Hint: In `members[2][3] = 1500`, the first
index picks the record and the second picks the field. Constraint: Change 
values by index; do not rebuild the list.</p>"""

"""3.<p>Add a clean-up step to 'gym_members.py' that removes every inactive 
member from `members` using `remove()`, then removes the record at index 0 
using `pop()` and prints it as 'Removed: ...'. Make at least 2 members 
inactive before testing. Hint: Removing items while looping over the same 
list skips elements, so loop over a copy such as `members[:]` or first 
collect the records to remove.</p>
"""


"""4.<p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update 
fee by name, 3 Remove by name, 4 Exit). Test by updating a member's fee to 
₹1,800, removing one member, and removing the unknown name 'Zoya', which 
must print 'Member not found'. Paste the outputs as a comment at the end of 
the file. Hint: Loop with `range(len(members))` to find the record whose 
name matches.</p>"""

members = [
    [1, "Aarav Patel", "Ahmedabad", 1200, True],
    [2, "Diya Shah", "Surat", 1000, True],
    [3, "Rohan Mehta", "Ahmedabad", 1500, True],
    [4, "Neha Joshi", "Vadodara", 1100, True],
]

for i in range(len(members)):
    if members[i][2] == "Ahmedabad":
        members[i][3] += 200

members[1][-1] = False
members[2][-1] = False
members[3][2] = "Rajkot"

for member in members[:]:
    if not member[-1]:
        members.remove(member)

removed_first = members.pop(0)
print(f"Removed: {removed_first}")

while True:
    print("\n1. Show all")
    print("2. Update fee by name")
    print("3. Remove by name")
    print("4. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        for member in members:
            print(member)
    elif choice == "2":
        name = input("Enter member name: ").strip()
        new_fee = int(input("Enter new fee: ").strip())
        found = False
        for i in range(len(members)):
            if members[i][1] == name:
                members[i][3] = new_fee
                found = True
                print("Fee updated.")
                break
        if not found:
            print("Member not found")
    elif choice == "3":
        name = input("Enter member name: ").strip()
        found = False
        for i in range(len(members)):
            if members[i][1] == name:
                members.pop(i)
                found = True
                print("Member removed.")
                break
        if not found:
            print("Member not found")
    elif choice == "4":
        break
    else:
        print("Invalid choice")
