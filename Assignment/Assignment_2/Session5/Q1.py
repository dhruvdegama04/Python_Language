"""
1.<p>Build a nested dictionary named `rooms` in a file named 
'pg_room_register.py' for 6 rooms of a fictional PG in Surat. Each key is a 
room number such as 'R101', and each value is a dictionary with 'occupant' 
(a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). 
Loop with `items()` and print one line per room showing the room, the 
occupant or 'Vacant', and the rent.</p>

2.<p>Extend 'pg_room_register.py' to update values in place: raise the rent 
of every room with sharing 1 by 10% (rounded to a whole rupee with `round()`)
, change the occupant of 'R103' to a new name, and set one occupied room's 
occupant back to None. Print the register before and after the changes. Hint: 
A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.</p>

3.<p>Add a 'meals' dictionary inside each room's dictionary in 
'pg_room_register.py', with the keys 'breakfast', 'lunch' and 'dinner' 
set to True or False. Then print a monthly bill line for every occupied room: 
the rent plus ₹30 a day for breakfast, ₹60 for lunch and ₹60 for dinner, for 
a 30-day month. Hint: `rooms['R101']['meals']['lunch']` reads three levels deep.</p>

4.<p>Finish 'pg_room_register.py' by asking the user for a room number and 
printing that room's occupant and monthly bill, or 'Vacant' for a vacant room.
Test with a vacant room, an occupied room with all three meals, and 'R999', 
which must print 'Room not found'. Paste the three outputs as a comment at 
the end of the file. Hint: Check `if room in rooms:` before reading the key. 
Constraint: Do not use try/except.</p>"""

rooms = {
    "R101": {"occupant": "Aarav Patel", "rent": 8500, "sharing": 1},
    "R102": {"occupant": None, "rent": 5500, "sharing": 2},
    "R103": {"occupant": "Rohan Shah", "rent": 4500, "sharing": 3},
    "R201": {"occupant": "Diya Mehta", "rent": 8000, "sharing": 1},
    "R202": {"occupant": "Kabir Desai", "rent": 6000, "sharing": 2},
    "R203": {"occupant": None, "rent": 4200, "sharing": 3},
}

print("Before updates:")
for room_no, info in rooms.items():
    occupant_label = info["occupant"] if info["occupant"] is not None else "Vacant"
    print(f"{room_no}: {occupant_label} | Rent: ₹{info['rent']}")

for room_no, info in rooms.items():
    if info["sharing"] == 1:
        info["rent"] = round(info["rent"] * 1.10)

rooms["R103"]["occupant"] = "Meera Joshi"
rooms["R202"]["occupant"] = None

print("\nAfter updates:")
for room_no, info in rooms.items():
    occupant_label = info["occupant"] if info["occupant"] is not None else "Vacant"
    print(f"{room_no}: {occupant_label} | Rent: ₹{info['rent']}")

meals_plan = {
    "R101": {"breakfast": True, "lunch": True, "dinner": True},
    "R102": {"breakfast": False, "lunch": False, "dinner": False},
    "R103": {"breakfast": True, "lunch": False, "dinner": True},
    "R201": {"breakfast": False, "lunch": True, "dinner": True},
    "R202": {"breakfast": False, "lunch": False, "dinner": False},
    "R203": {"breakfast": False, "lunch": False, "dinner": False},
}

for room_no, info in rooms.items():
    info["meals"] = meals_plan[room_no]

DAYS = 30
BREAKFAST_RATE = 30
LUNCH_RATE = 60
DINNER_RATE = 60

print("\nMonthly bills (occupied rooms):")
for room_no, info in rooms.items():
    if info["occupant"] is not None:
        daily_meals = (
            (BREAKFAST_RATE if info["meals"]["breakfast"] else 0)
            + (LUNCH_RATE if info["meals"]["lunch"] else 0)
            + (DINNER_RATE if info["meals"]["dinner"] else 0)
        )
        monthly_bill = info["rent"] + daily_meals * DAYS
        print(f"{room_no} ({info['occupant']}): ₹{monthly_bill}")

query_room = input("\nEnter room number: ").strip()

if query_room in rooms:
    info = rooms[query_room]
    if info["occupant"] is None:
        print(f"{query_room}: Vacant")
    else:
        daily_meals = (
            (BREAKFAST_RATE if info["meals"]["breakfast"] else 0)
            + (LUNCH_RATE if info["meals"]["lunch"] else 0)
            + (DINNER_RATE if info["meals"]["dinner"] else 0)
        )
        monthly_bill = info["rent"] + daily_meals * DAYS
        print(f"{query_room} | Occupant: {info['occupant']} | Monthly Bill: ₹{monthly_bill}")
else:
    print("Room not found")