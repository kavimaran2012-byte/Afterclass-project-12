n= int(input("Enter a number, and I will tell you how many digits it has:\n"))

count=0

while n>0:
    n=n//10
    count+=1
print("The number has", count, "digits.")