#Write a program to check how many times a character is repeated in a word?

Sentence=input("Enter any sentence")
charfind=input(input("Enter the charachter"))
count=0
length=len(Sentence)
for i in range (0,length):
    if Sentence[i]==charfind:
       count=count+1
print("the number of accurence of char find is",count)
