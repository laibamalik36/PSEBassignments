# Student result and grade evaluation
student_name = "Ali"
marks = 75
passing_marks = 50

print("=== Exam Result ===")
print(f"Student : {student_name}")
print(f"Marks   : {marks}/100")

# Validate marks and determine result
if marks < 0 or marks > 100:
    print("Status  : Invalid marks (must be between 0 and 100)")
elif marks >= passing_marks:
    if marks >= 85:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    else:
        grade = "C"

    print("Status  : Pass")
    print(f"Grade   : {grade}")
else:
    print("Status  : Fail")
    print("Grade   : F")