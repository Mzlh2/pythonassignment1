# Name: [Shruti Soumya]
# Roll No: [2501060028]
# Course: BCA
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App
# Date: [14/11/2025]
# Task 1: Welcome Message
print("   Welcome to the Student Profile CLI Tool")
print("This tool will collect your details and demonstrate Python basics.\n")
#Task 2: Input & Variables
student_full_name = input("Enter your Full Name: ")
roll_number = input("Enter your Roll Number: ")
program = input("Enter your Program: ")
university_name = input("Enter your University Name: ")
city = input("Enter your City: ")
age = int(input("Enter your Age: "))
hobby = input("Enter one Hobby: ")
print("\n")
#Task 3: Operators Demonstration
num1 = float(input("Enter a number (num1): "))
num2 = float(input("Enter another number (num2): "))
print(f"\n1. Arithmetic Operators (num1={num1}, num2={num2}):")
print(f"   Sum (num1 + num2):       {num1 + num2}")
print(f"   Difference (num1 - num2):{num1 - num2}")
print(f"   Product (num1 * num2):   {num1 * num2}")
print(f"   Division (num1 / num2):    {num1 / num2}")
print(f"   Modulus (num1 % num2):   {num1 % num2}")
print(f"   Exponent (num1 ** num2): {num1 ** num2}")
print(f"   Floor Div (num1 // num2):{num1 // num2}")
print("\n2. Assignment Operators:")
temp_num = num1
temp_num += num2
print(f"   num1 += num2: {temp_num}")
print("\n3. Comparison Operators:")
print(f"   Is num1 > num2?  {num1 > num2}")
print(f"   Is num1 == num2? {num1 == num2}")
print(f"   Is num1 != num2? {num1 != num2}")
print("\n4. Logical Operators:")
print(f"   (num1 > 0) and (num2 > 0): {(num1 > 0) and (num2 > 0)}")
print(f"   (num1 > 0) or (num2 < 0):  {(num1 > 0) or (num2 < 0)}")
print(f"   not (num1 > 0):          {not (num1 > 0)}")
print("\n5. Identity Operators (is, is not):")
list_a = [1, 2, 3]
list_b = list_a
list_c = [1, 2, 3]
print(f"   list_a is list_b: {list_a is list_b}")
print(f"   list_a is list_c: {list_a is list_c}")
print(f"   list_a is not list_c: {list_a is not list_c}")
print("\n6. Membership Operators (in, not in):")
print(f"   Is 'a' in your name ('{student_full_name}')? {'a' in student_full_name.lower()}")
print(f"   Is 'z' not in your name ('{student_full_name}')? {'z' not in student_full_name.lower()}")
print("\n")
#Task 4: Python Strings & Formatting
print("String Operations")
greeting = "Hello, " + student_full_name + "!"
print(f"Concatenation: {greeting}")
print(f"f-string: Your hobby is {hobby}.")
print("Escape Chars: \tThis line uses a tab.\nThis line is on a new line.")
print("Escape Chars: This is a \"quoted\" string.")
print("\nString Methods:")
print(f"  1. UPPERCASE Name: {student_full_name.upper()}")
print(f"  2. lowercase Name: {student_full_name.lower()}")
print(f"  3. Title Case Hobby: {hobby.title()}")
print(f"  4. Replaced 'a' with '@': {student_full_name.replace('a', '@')}")
print(f"  5. Count 'a' in Name: {student_full_name.lower().count('a')}")
print("\n")
#Task 5: Final Output — Student Profile Card
print("Your Generated Profile Card")
profile_card = f"""
{'-'*40}
           STUDENT PROFILE SYSTEM
{'-'*40}
Name:            {student_full_name}
Roll No:         {roll_number}
Course:          {program}
University:      {university_name}
City:            {city}
Age:             {age}
Hobby:           {hobby}
{'-'*40}
Welcome to Python Programming !
"""
print(profile_card)
#Task 6: Bonus Task
save_choice = input("Do you want to save your profile to a .txt file? (yes/no): ")
if save_choice.lower() == 'yes':
    try:
        with open("student_profile.txt", "w") as f:
            f.write(profile_card)
        print("\nSUCCESS: Profile saved to 'student_profile.txt'")
    except Exception as e:
        print(f"\nERROR: Could not save file. {e}")
else:
    print("\nProfile was not saved.")

print("\n-End of Program")