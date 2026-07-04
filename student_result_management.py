# ==========================================
#        Rabindranath Tagore HIGH SCHOOL
#       Student Result Management System
# ==========================================

# School Name
school_name = "ABC HIGH SCHOOL"

# Student Details
student_name = input("Enter Student Name : ")
roll_no = input("Enter Roll Number     : ")
student_class = input("Enter Class          : ")

# Subject Marks
telugu = int(input("Enter Telugu Marks   : "))
english = int(input("Enter English Marks  : "))
maths = int(input("Enter Maths Marks    : "))
science = int(input("Enter Science Marks  : "))
hindi = int(input("Enter Hindi Marks    : "))
social = int(input("Enter Social Marks   : "))

# Total, Average and Percentage
total = telugu + english + maths + science + hindi + social
average = total / 6
percentage = (total / 600) * 100

# Pass or Fail
if (telugu >= 35 and english >= 35 and maths >= 35 and
    science >= 35 and hindi >= 35 and social >= 35):
    result = "PASS"
else:
    result = "FAIL"

# Grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 35:
    grade = "E"
else:
    grade = "F"

# Display Result
print("\n")
print("=" * 50)
print("          ", school_name)
print("      STUDENT RESULT REPORT")
print("=" * 50)

print("Student Name :", student_name)
print("Roll Number  :", roll_no)
print("Class        :", student_class)

print("-" * 50)
print("Subject\t\tMarks")
print("-" * 50)
print("Telugu\t\t", telugu)
print("English\t\t", english)
print("Maths\t\t", maths)
print("Science\t\t", science)
print("Hindi\t\t", hindi)
print("Social\t\t", social)
print("-" * 50)

print("Total Marks  :", total, "/ 600")
print("Average      :", round(average, 2))
print("Percentage   :", round(percentage, 2), "%")
print("Grade        :", grade)
print("Result       :", result)

print("=" * 50)
print("Congratulations!" if result == "PASS" else "Better Luck Next Time!")
print("=" * 50)