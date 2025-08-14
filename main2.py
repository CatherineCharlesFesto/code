#Write a program to reverse the string entered by the user.
Word=input("Enter a word")
length=len(Word)
for i in (length-1,-1,-1):
    print(Word [i],end="")
