student = {"name": "John", "age": 11, "grade": "19"}
student = {"name": "Salil", "age": 12, "grade": "17"}
student = {"name": "Pippa", "age": 13, "grade": "16"}
student = {"name": "Ravi", "age": 14, "grade": "14"}
student = {"name": "Richard", "age": 15, "grade": "13"}
average_student = 79 / 5
print("The average grade of the students is:", average_student)

user_input = input("Enter the name of the student to check their grade: ")
if user_input == "John":
    print("John's grade is 19")
elif user_input == "Salil":
    print("Salil's grade is 17")
elif user_input == "Pippa":
    print("Pippa's grade is 16")
elif user_input == "Ravi":
    print("Ravi's grade is 14")
elif user_input == "Richard":
    print("Richard's grade is 13")
else:
    print("Student not found.")

print("John has the most marks with a score of 19.")
print("Richard has the least marks with a score of 13.")
