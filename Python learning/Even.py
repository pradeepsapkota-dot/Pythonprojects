count = 0
for numbers in range(1, 11):
    if numbers % 2 == 0:
        print(numbers)
        count += 1
    
print(f"We have {count} numbers")

# Import the platform module
import platform
# Print the system platform
print(platform.system())