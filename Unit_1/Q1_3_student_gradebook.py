# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll_no = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input("Marks in subject " + str(j + 1) + " (out of 100): ")) for j in range(4))
    students.append((roll_no, name, marks))

# Store all records as a nested tuple, as required.
students = tuple(students)
results = []
subject_totals = [0, 0, 0, 0]
pass_all = 0

for roll_no, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"
    if all(mark >= 40 for mark in marks):
        pass_all += 1
    for j in range(4):
        subject_totals[j] += marks[j]
    results.append((name, total, percentage, grade))

print("\n--- STUDENT RESULTS ---")
for name, total, percentage, grade in results:
    print(f"{name}: Total={total:.1f}/400, Percentage={percentage:.2f}%, Grade={grade}")

if results:
    ranked = sorted(results, key=lambda item: item[2], reverse=True)
    print("\nClass topper:", ranked[0][0], f"({ranked[0][2]:.2f}%)")
    print("Lowest scorer:", ranked[-1][0], f"({ranked[-1][2]:.2f}%)")
    print("Subject-wise averages:", tuple(round(total / n, 2) for total in subject_totals))
    print("Students passing all subjects:", pass_all)
    ranked_names = tuple(item[0] for item in ranked)
    print("Ranked student names:", ranked_names)
else:
    print("No student records entered.")
