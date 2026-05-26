"""n = int(input("Enter a number: "))

print(f"Prime numbers up to {n}:")
for i in range(2, n + 1):
    is_prime = True
    for j in range(2, i):
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        print(i, end=" ")"""
def is_prime(n):
    if n<2:
        return False
    for i in range(2,n+1):
        if n%i==0:
            return False
        return True
n=int(input("Enter a number: "))
print(f"The prime number up to {n}: ")
for i in range(2,n+1):
    if is_prime(i):
        print(i,end=" ")