#taking marks for 5 subjects
m1 = int(input("Enter marks for Subject 1: "))
m2 = int(input("Enter marks for Subject 2: "))
m3 = int(input("Enter marks for Subject 3: "))
m4 = int(input("Enter marks for Subject 4: "))
m5 = int(input("Enter marks for Subject 5: "))

#calculate total marks
total = m1 + m2 + m3 + m4 + m5

#calculate percentage
percentage = total / 5

#decide grade based on percentage
if percentage >= 90:
    grade = "A+ (Outstanding)"
elif percentage >= 80:
    grade = "A (Excellent)"
elif percentage >= 70:
    grade = "B (Good)"
elif percentage >= 60:
    grade = "C (Average)"
elif percentage >= 50:
    grade = "D (Pass)"
else:
    grade = "F (Fail)"

#check pass or fail
if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40 and m5 >= 40:
    result = "Pass"
else:
    result = "Fail"

#print results
print("--- RESULT ---")
print("Marks:", m1, m2, m3, m4, m5)
print("Total :", total)
print("Percentage:", percentage)
print("Grade:", grade)
print("Final Result:", result)