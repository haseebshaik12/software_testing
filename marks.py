subject1= int(input("Enter marks of subject 1: "))
subject2= int(input("Enter marks of subject 2: "))
subject3= int(input("Enter marks of subject 3: "))

total_marks= subject1 + subject2 + subject3
average_marks= total_marks / 3
percentage= (total_marks / 300) * 100

print("Total Marks: ", total_marks)
print("Average Marks: ", average_marks)

if percentage >= 75:
    print("Distinction")
elif percentage >= 60 and percentage < 75:
    print("First Class")
elif percentage >= 35 and percentage < 60:
    print("pass")
else:
    print("Fail")