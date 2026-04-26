# 📌 Step 2: Program Introduction
print("Welcome to Smart Voting & Student Management System")

# 📌 Step 3: Voting Data Input
votes = []

num_voters = int(input("Enter number of voters: "))

for i in range(num_voters):
    candidate = input(f"Enter vote for voter {i+1}: ")
    votes.append(candidate)

# 📌 Step 4: Frequency Counter Using Dictionary
vote_count = {}

for vote in votes:
    if vote in vote_count:
        vote_count[vote] = vote_count[vote] + 1
    else:
        vote_count[vote] = 1

# 📌 Step 5: Display Vote Results
print("\nVote Results:")
for candidate, count in vote_count.items():
    print(candidate, ":", count)

# 📌 Step 6: Winner Detection
max_votes = 0
winner = ""

for candidate, count in vote_count.items():
    if count > max_votes:
        max_votes = count
        winner = candidate

print("\nWinner is Candidate", winner)

# 📌 Step 7: Student Management (Bonus Feature)
students = {
    "John": {"math": 80, "science": 75},
    "Alex": {"math": 90, "science": 85}
}

print("\nStudent Total Marks:")
for name, subjects in students.items():
    total = 0
    for mark in subjects.values():
        total = total + mark
    print(name, "Total =", total)

# 📌 Step 8: Searching Feature
search = input("\nEnter candidate or student name to search: ")

# Search in voting
if search in vote_count:
    print(f"{search} got {vote_count[search]} votes")

# Search in student
elif search in students:
    print(search, "marks:", students[search])

else:
    print("Not found!")


# 📌 Step 9: Debugging Practice

# winner = ""
# max_votes = 0

# for candidate in vote_count:
#     if vote_count[candidate] > max_votes:
#         winner = candidate

winner = ""
max_votes = 0

for candidate in vote_count:
    if vote_count[candidate] > max_votes:
        max_votes = vote_count[candidate]   # ✔ এটা add করতে হবে
        winner = candidate

print("\nWinner :", winner)