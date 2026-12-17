# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 1
# Question Number: 1.3

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll_no = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): "))
                  for j in range(4))
    students.append((roll_no, name, marks))

# Nested tuple: (roll number, name, (four subject marks))
student_records = tuple(students)
results = []
subject_totals = [0.0] * 4
passed_all = 0

print("\n----- STUDENT RESULT -----")
for roll_no, name, marks in student_records:  # tuple unpacking
    total = sum(marks)
    percentage = total / 4
    grade = get_grade(percentage)
    results.append((name, total, percentage, grade))
    for index, mark in enumerate(marks):
        subject_totals[index] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll_no} | {name} | Total: {total:.1f}/400 | "
          f"Percentage: {percentage:.2f}% | Grade: {grade}")

if results:
    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    averages = [total / len(student_records) for total in subject_totals]
    ranking = tuple(item[0] for item in sorted(results,
                                               key=lambda item: item[2],
                                               reverse=True))
    print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("Subject-wise averages:", [round(avg, 2) for avg in averages])
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple of names:", ranking)
else:
    print("No student records entered.")
