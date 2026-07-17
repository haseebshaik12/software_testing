salary = int(input("Enter your salary: "))
experience = int(input("Enter your experience: "))

if experience>=5:
    if salary < 50000:
        salary = salary + (salary * 0.20)
        print("You are eligible for a 20% bonus. Your new salary is: ", salary)
    else:
        salary = salary + (salary * 0.10)
        print("You are eligible for a 10% bonus. Your new salary is: ", salary)


else:
    print("No bonus")