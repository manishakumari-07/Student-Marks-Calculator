name = input("Enter your name: ")

maths = float(input("Enter Maths marks: "))
physics = float(input("Enter Physics marks: "))
computer = float(input("Enter Computer marks: "))

if maths < 0 or maths > 100:
    print("Invalid Maths marks")

elif physics < 0 or physics > 100:
    print("Invalid Physics marks")

elif computer < 0 or computer > 100:
    print("Invalid Computer marks")

else:
    print("Marks are valid")

    total = maths + physics + computer
    average = round(total / 3, 2)
    percentage = round((total / 300) * 100, 2)

    print("Student:", name)
    print("Total marks:", total)
    print("Average marks:", average)
    print("Percentage:", percentage, "%")

    if average >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")

    if percentage >= 80:
        print("Grade A")
        print("Excellent performance!")

    elif percentage >= 60:
        print("Grade B")
        print("Good performance!")

    elif percentage >= 40:
        print("Grade C")
        print("Average performance!")

    else:
        print("Grade D")
        print("Need to improve performance!")

print("I am learning Git and GitHub!")