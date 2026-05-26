def ex4(n):
    return n
def main():
    try:
        n=int(input("Enter a number: "))
        expo=ex4(n)
        print("The exponent is: ", expo)
    except ValueError:
        print("Please enter integer only")
    else:
        print("This is a vaild number")
if __name__=="__main__":
    main()