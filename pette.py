#Write a program to demonstrate a Floyd triangle pattern?
number = int(input("Enter the number of lines"))
count = 1
for i in range(1, number + 1):
    for j in range(i):
        print(count,end=" ")
        count += 1
    print()
