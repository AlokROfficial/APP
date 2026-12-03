'''Assignment
Scenario 2
'''

import sys
import random
import math
from datetime import date
from collections import defaultdict
from itertools import combinations
from functools import reduce

# Student details
students = [
    ("Sinchana", "cse", 85),
    ("Amrutha", "cse", 78),
    ("Niveditha", "cse", 92),
    ("Vidya", "ai", 88),
    ("Maanya", "ai", 81),
    ("keerthana", "ai", 90),
    ("Shobitha", "ds", 76),
    ("vinay", "ds", 84),
    ("Alok", "ds", 71),
    ("Prajwal", "cs", 91),
    ("Surya", "cs", 86),
    ("Kusum", "cs", 89)
]

# Enter the required team size here
team_size = 2

# Create department dictionary
dept = defaultdict(list)

for name, deptt, marks in students:
    dept[deptt].append((name, marks))

# Display project allocation details
print("========Project team allocation=======")
print("Team size:", team_size)
print("Allocation date:", date.today())

# Randomly select a department
deptt = random.choice(list(dept.keys()))
print("Department:", deptt)

# Get students from selected department
dept_std = dept[deptt]

# Check whether enough students are available
if len(dept_std) < team_size:
    print("Not enough students to create a team")
else:
    # Generate all possible combinations
    possible_teams = list(combinations(dept_std, team_size))

    # Randomly select one team
    selected_teams = random.choice(possible_teams)

    # Extract marks
    marks = [student[1] for student in selected_teams]

    # Calculate total marks using reduce
    total_m = reduce(lambda x, y: x + y, marks)

    # Calculate average marks
    avg_marks = total_m / len(selected_teams)

    # Display selected team
    print("\nSelected team")

    for i, (name, marks) in enumerate(selected_teams, start=1):
        print(i, ".", name, "-", marks)

    # Display total marks
    print("\nTotal marks:", total_m)

    # Display average marks
    print("Average marks:", format(avg_marks, ".2f"))