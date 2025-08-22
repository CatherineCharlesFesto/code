#Write a program to demonstrate the numbers in a diamond pattern?
number=int(input("Enter the number of lines"))
for i in range (number,0,-1):
    for j in range (i):
        print("*",end= " ")
    print()
