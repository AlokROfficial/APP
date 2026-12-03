'''Assignment
scenario 1'''
import random
from datetime import date
from collections import Counter
from functools import reduce
students= {
    "tarun":[82,91,49],
    "dhanush":[65,72,68],
    "harshitha":[91, 95, 89],
    "manoj":[76,81,79],
    "amogh":[88, 84, 92]
}
avgs={}
for name, marks in students.items():
    total=reduce(lambda x,y: x+y, marks)
    average=total/len(marks)
    avgs[name]=average
print("------Student performance analyzer-----")
for name,average in avgs.items():
    print(name,":", round(average,2))
highest_std=max(avgs,key=avgs.get)
print("\n Highest avergae:")
print(highest_std,":",round(avgs[highest_std],2))
selected_std=random.choice(list(students.keys()))
print("\n Randomly selected student")
print(selected_std)
print("\nCurrent date")
print(date.today())
grades=[]
for average in avgs.values():
    if average>=90:
        grades.append("A")
    elif average>=80:
                grades.append("B")
    elif average>=70:
                    grades.append("C")
    elif average>=60:
                    grades.append("D")
    else:
            grades.append("F")
grade_count=Counter(grades)
print("\n Grade Classification")
print(grade_count)
print("\nTotal marks of each student:")
for name, marks in students.items():
        total=reduce(lambda x,y:x+y, marks)
        print(name,":",total)