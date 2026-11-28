"""
1.<p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 
route tuples. Each route is a mixed tuple: train name (a fictional name), 
from city, to city, departure time as an 'HH:MM' string, distance in km 
(integer) and AC available (True or False). Use real Indian cities. 
Print each route as one readable line.</p>

2.<p>Extend 'train_timetable.py' to use slicing. For every route, print the 
two cities with `route[1:3]` and the last two fields with `route[-2:]`. 
Then print the first three routes with `routes[:3]` and every second route 
with a step of 2. Hint: The end index of a slice is excluded, so `route[1:3]`
stops before index 3.</p>

3.<p>Write a function `reschedule(routes, index, new_time)` in 
'train_timetable.py' that returns a new `routes` tuple in which only the 
route at that index has the new departure time. If the index is not valid, 
print 'Invalid route number' and return `routes` unchanged. Print the old 
and new tuples to show the change. Constraint: Do not assign to a tuple; 
convert with `list()` and back with `tuple()`.</p>

4.<p>Finish 'train_timetable.py' with a function `fare(route)` that returns 
the fare rounded to 2 decimals: distance x ₹1.20 for non-AC and distance x 
₹2.10 for AC. Print a fare table with train name, from city, to city and fare 
for all 6 routes. Test `reschedule` with index 2 and index 8 and paste all 
outputs as a comment at the end of the file.</p>"""

routes = (
    ("Deccan Horizon Express", "Mumbai", "Pune", "06:15", 150, True),
    ("Deccan Arrow Express", "Pune", "Bengaluru", "21:30", 840, True),
    ("Malwa Zephyr Mail", "Jaipur", "Delhi", "07:45", 270, False),
    ("Ganga Sunbeam Express", "Varanasi", "Kolkata", "18:10", 680, True),
    ("Coromandel Pearl Express", "Chennai", "Hyderabad", "14:20", 625, False),
    ("Sabarmati Wind Express", "Ahmedabad", "Surat", "09:05", 265, False),
)

for route in routes:
    print(f"{route[0]} | {route[1]} -> {route[2]} | Dep: {route[3]} | {route[4]} km | AC: {route[5]}")

for route in routes:
    print("Cities:", route[1:3], "Distance & AC:", route[-2:])

print("First three routes:", routes[:3])
print("Every second route:", routes[::2])


def reschedule(routes, index, new_time):
    if not isinstance(index, int) or index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    routes_list = list(routes)
    old_route = routes_list[index]
    route_fields = list(old_route)
    route_fields[3] = new_time
    updated_route = tuple(route_fields)
    routes_list[index] = updated_route
    new_routes = tuple(routes_list)

    print("Old route:", old_route)
    print("New route:", updated_route)
    return new_routes


def fare(route):
    rate = 2.10 if route[5] else 1.20
    return round(route[4] * rate, 2)


print("\nFare Table:")
print(f"{'Train Name':<26} {'From':<12} {'To':<12} {'Fare (INR)':>10}")
print("-" * 64)
for route in routes:
    print(f"{route[0]:<26} {route[1]:<12} {route[2]:<12} {fare(route):>10.2f}")

print("\nTesting reschedule with index 2:")
routes = reschedule(routes, 2, "08:10")

print("\nTesting reschedule with index 8:")
routes = reschedule(routes, 8, "11:00")