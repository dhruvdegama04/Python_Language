"""1.<p>Create a file named 'cricket_innings.py' with a list `overs` holding the 
runs scored in each of 20 overs by a fictional team, 'Sabarmati Strikers', 
with every value between 0 and 22. Use a for loop directly on the list to 
calculate and print the total score and the number of overs in which 10 or 
more runs were scored.</p>"""

"""2.<p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 
'Over N: runs' for every over, with N starting at 1. Then print the over 
number with the highest runs and the over number with the lowest runs; 
for a tie, report the first one. Constraint: Do not use `max()`, `min()`, 
`sum()` or `enumerate()`; use a loop and indexing.</p>"""

"""3.<p>Add a list `cumulative` to 'cricket_innings.py' that holds the running 
total after each over, built with a loop over `range(len(overs))` and 
`append()`. Print each over's running total next to its runs. Hint: 
For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; 
the first over is just `overs[0]`.</p>
"""

"""4.<p>Finish 'cricket_innings.py' by printing the over number in which the 
running total first reached 50, 100 and 150, or 'not reached' 
when it never did. Run the program for your 20-over list and for a second 
list of only 8 overs, so that it works with any list length. Paste both 
outputs as a comment at the end of the file. Hint: Use `len(overs)` 
instead of the number 20.</p>"""


overs = [6, 11, 4, 15, 8, 2, 12, 9, 18, 5, 7, 10, 3, 14, 1, 16, 8, 13, 6, 9]

total_score = 0
high_scoring_overs = 0

for runs in overs:
    total_score += runs
    if runs >= 10:
        high_scoring_overs += 1

print("Sabarmati Strikers Total Score:", total_score)
print("Overs with 10 or more runs:", high_scoring_overs)

highest_runs = overs[0]
highest_over = 1
lowest_runs = overs[0]
lowest_over = 1
cumulative = []

reached_50 = "not reached"
reached_100 = "not reached"
reached_150 = "not reached"

for i in range(len(overs)):
    runs = overs[i]
    over_number = i + 1
    if i == 0:
        cumulative.append(runs)
    else:
        cumulative.append(cumulative[i - 1] + runs)
    current_total = cumulative[i]
    if reached_50 == "not reached" and current_total >= 50:
        reached_50 = over_number
    if reached_100 == "not reached" and current_total >= 100:
        reached_100 = over_number
    if reached_150 == "not reached" and current_total >= 150:
        reached_150 = over_number
    print(f"Over {over_number}: {runs} (Total: {current_total})")
    if runs > highest_runs:
        highest_runs = runs
        highest_over = over_number
    if runs < lowest_runs:
        lowest_runs = runs
        lowest_over = over_number

print("Highest runs in Over:", highest_over)
print("Lowest runs in Over:", lowest_over)
print("First reached 50 in Over:", reached_50)
print("First reached 100 in Over:", reached_100)
print("First reached 150 in Over:", reached_150)
