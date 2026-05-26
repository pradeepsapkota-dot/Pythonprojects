a=int(input("Enter 1st number: "))
b=int(input("Enter 2nd number: "))
c=int(input("Enter 3rd number: "))
sum=a+b+c
if(a>b and a>c):
    print("Largest: ",a)
else:
    print("Smallest: ",a)
if(b>a and b>c):
    print("Largest: ",b)
else:
    print("Smallest: ",b)
if(c>a and c>b):
    print("Largest: ",c)
else:
    print("Smallest: ",c)
if(a==b==c):
    print("They are equal")

print("Sum:", sum)