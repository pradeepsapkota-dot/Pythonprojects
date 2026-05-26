def sum_digits(a):
    if a==0:
        return 0
    else:
        return a + sum_digits(a-1)
    
print(sum_digits(4))    
