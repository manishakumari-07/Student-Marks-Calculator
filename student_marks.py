name = input("Enter your name: ")

maths = float(input("Enter Maths marks: "))
physics = float(input("Enter Physics marks: "))
computer = float(input("Enter Computer marks: "))

total = maths + physics + computer
average = total / 3

print("Student:", name)
print("Total marks:", total)
print("Average marks:", average)
print("I am learning Git and GitHub!")