def claculate(a,b,op):
    if(op=="+"):
        return a+b
    elif(op=="-"):
        return a-b
    
op=input("Enter + or -:")
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
result=claculate(a,b,op)
print(result)

