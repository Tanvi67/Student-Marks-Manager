students = []
n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    students.append((name, marks))

print("\nStudent Records:")
for name, marks in students:
    print(f"{name}: {marks:g}")

if students:
    average = sum(marks for name, marks in students) / len(students)
    print(f"Class Average: {average:.2f}")
else:
    print("No student records available.")
