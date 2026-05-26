import random
import statistics as s

data = [random.randint(1, 100) for _ in range(20)]

avg = s.mean(data)
std_dev = s.stdev(data)

def above_average(data):
    return [num for num in data if num > avg]

above_avg = above_average(data)

print("Numbers", data)
print(f"Average: {avg}, Standard deviation: {std_dev}")
print("Numbers above average: ", above_avg)

if len(above_avg) > len(data) / 2:
    print("High dataset")
else:
    print("Balanced dataset")