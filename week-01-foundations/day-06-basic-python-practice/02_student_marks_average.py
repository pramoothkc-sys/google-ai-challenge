"""
Day 6 – Practice Program 2: Student Marks and Average Calculator
Google – The Big Code, Week 1 Foundations

Reads marks for 5 subjects (out of 100), computes total, average,
and assigns a simple letter grade.
"""

print("--- Student Marks and Average Calculator ---")
subject_count = 5
marks_list = []

for subject_num in range(1, subject_count + 1):
    mark = float(input(f"Enter marks for Subject {subject_num} (out of 100): "))
    marks_list.append(mark)

# Calculate total using a simple loop
total_marks = 0.0
for mark in marks_list:
    total_marks = total_marks + mark

average = total_marks / subject_count

# Assign a simple grade based on average
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("\n--- Result Summary ---")
print("Marks Entered:", marks_list)
print(f"Total Marks  : {total_marks:.1f} / {subject_count * 100}")
print(f"Average      : {average:.2f}")
print(f"Grade        : {grade}")
