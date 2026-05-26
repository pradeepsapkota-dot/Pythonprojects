def check_int(value):
    if isinstance(value, int):
        print(f"{value} is an integer")
    else:
        print(f"{value} is NOT an integer")

def check_float(value):
    if isinstance(value, float):
        print(f"{value} is a float")
    else:
        print(f"{value} is NOT a float")

def check_str(value):
    if isinstance(value, str):
        print(f'"{value}" is a string')
    else:
        print(f'"{value}" is NOT a string')


# Example tests
check_float(3.14)
check_int(9)
check_int("65")
check_str("Hello")
check_float(10)

