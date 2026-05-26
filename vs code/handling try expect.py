# 1) Safe integer input
# TASK: Ask for an integer and print its square. If input is invalid, print "Invalid number".
# TODO:
def ex1(a):
    return a**2
def main():
    try:
           l=int(input("Enter a number: "))
           result = ex1(l)
           print(f"The square is: {result}")
    except ValueError:
        print("Invalid number")
if __name__== "__main__":
    main()


# 2) Two-number division
# TASK: Ask for two integers a and b, print a/b, handling ZeroDivisionError and ValueError with friendly messages.
# TODO:
def ex2(a,b):
    return a/b
def main():
    try:
        a=int(input("Enter the First numbers: "))
        b=int(input("Enter the second number: "))
        div= ex2(a,b)
        print(f"The division is: {div}")
    except ZeroDivisionError:
        print("Error: Zero is in denominator")
    except ValueError:
        print("Error: Please enter a number: ") 
if __name__=="__main__":
    main()  


# 3) Multi-except with tuple
# TASK: Attempt to convert "3.14" to int and divide 10 by 0 inside the same try block.
# Catch (ValueError, ZeroDivisionError) together, print the exception message.
# TODO:
def ex3():
    r = "3.14"
    d = 10 / 0
    k = int(r)
    return k

def main():
    try:
        ex3()
    except (ValueError, ZeroDivisionError) as e:
        print("Caught an exception:", e)

if __name__ == "__main__":
    main()


# 4) Using else
# TASK: Ask for an integer n. If valid, print "n is valid" in else block (only when no exception).
# TODO:
def ex4(n):
    return n
def main():
    try:
        n=int(input("Enter a number: "))
        expo=ex4(n)
        print("The number is: ", expo)
    except ValueError:
        print("Please enter integer only")
    else:
        print("This is a vaild number")
if __name__=="__main__":
    main()



# 5) Using finally
# TASK: Try to open "data.txt" and print its contents. If file missing, print "File not found".
# Always print "Done" in a finally block.
# TODO:
def ex5():
    try:
        file=open("data.txt")
        content=file.read()
        print(content)
    except FileNotFoundError:
        print("File not Found")
    finally:
        print("Done")
ex5()
   