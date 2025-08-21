#Write a program to print all the prime numbers which come in the range entered by the user?
start=int(input("Enter the starting range"))
end=int(input("Enter the ending range"))
for i in range (start,end+1):
    # checkinng this becouse prime number are always grater than1 
    if i>1:
        for j in range (2,i):
            if i%j==0:
                break
        else:
            print(" a prime number",i)
                
            
            
        
        