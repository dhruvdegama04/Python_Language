import Q1 as lib
from Q1 import books_of, issue_book

initial_late = lib.days_late(10, 31)
initial_fine = lib.fine_amount(initial_late)
print(f"Fine for book issued on day 10 and returned on day 31: ₹{initial_fine}")

register = []
members = ["Aarav", "Meera", "Kabir"]

issue_book(register, "Aarav", "Atomic Habits", 1)
issue_book(register, "Aarav", "Clean Code", 3)
issue_book(register, "Meera", "The Pragmatic Programmer", 5)
issue_book(register, "Meera", "Deep Work", 8)
issue_book(register, "Kabir", "Introduction to Algorithms", 10)

print("\nIssued books by member:")
for member in members:
    print(f"{member}: {books_of(register, member)}")

while True:
    print("\n1 Issue book")
    print("2 Return book and show fine")
    print("3 Exit")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        member = input("Enter member name: ").strip()
        title = input("Enter book title: ").strip()
        issue_day = int(input("Enter issue day: "))
        lib.issue_book(register, member, title, issue_day)
        print(f"Issued '{title}' to {member} on day {issue_day}.")
    elif choice == "2":
        member = input("Enter member name: ").strip()
        title = input("Enter book title: ").strip()
        return_day = int(input("Enter return day: "))
        matched_index = None
        for idx, entry in enumerate(register):
            if entry["member"] == member and entry["title"] == title:
                matched_index = idx
                break
        if matched_index is None:
            print("Matching book record not found.")
        else:
            record = register.pop(matched_index)
            late = lib.days_late(record["issue_day"], return_day)
            fine = lib.fine_amount(late)
            print(f"Days late: {late}")
            print(f"Fine amount: ₹{fine}")
    elif choice == "3":
        print("Exiting library system.")
        break
    else:
        print("Invalid choice. Enter 1, 2, or 3.")