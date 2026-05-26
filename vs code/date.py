"""from datetime import datetime
now = datetime.now()
print(f"{now:%Y-%m-%d %H:%M:%S} Job finished")"""

""" Using the math and statistics modules:

Generate a list of 10 random integers between 1 and 100.
Print the square root of the maximum value.
Print the mean and standard deviation of the numbers."""
"""import random as r
import math
import statistics as s
d=[r.randint(1,100) for _ in range(10)]
print("Numbers: ", d)
max_value= max(d)
e=math.sqrt(max_value)
avg=s.mean(d)
q=s.stdev(d)
print(f"Sqaure root of maxmiun value is: {e:.2f}\n The mean of the numbers is: {avg:.2f}\n The standard deviation of the numbers is: {q:.2f}")
"""
"""def add_number(a,b):
    return a+b
def main():
    result=add_number(5,7)
    print(result)
if __name__=="__main__":
    main()"""

