#Write a program to calculate the sum of whole numbers.
start=int(input("Enter a number"))
stop=int(input("Enter a number"))
sum=0
for i in range (start,stop+1):
   sum=sum+i
print("the sum is",sum)