#Write a program to demonstrate a right angle triangle pattern?
number=int(input("Enter the number of lines"))
for i in range (1,number+1):
    for j in range (i):
        print("*",end= " ")
    print()
