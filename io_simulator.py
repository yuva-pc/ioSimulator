print("I/O System Simulator")
data = int(input("Enter data size: "))
choice = int(input("1.Single Buffer  2.Double Buffer  3.Circular Buffer: "))
import time
def single_buffer(data):
    total_time = 0
    for i in range(data):
        time.sleep(0.1)  # input
        time.sleep(0.1)  # processing
        total_time += 0.2
    return total_time
def double_buffer(data):
    total_time = 0
    for i in range(data):
        time.sleep(0.1)  # input
        total_time += 0.1  # processing overlaps
    return total_time
def circular_buffer(data):
    total_time = data * 0.08
    return total_time
if choice == 1:
    t = single_buffer(data)
    print("Using Single Buffer")
elif choice == 2:
    t = double_buffer(data)
    print("Using Double Buffer")
elif choice == 3:
    t = circular_buffer(data)
    print("Using Circular Buffer")
else:
    print("Invalid choice")
    exit()

print("Total Time Taken:", t)
print("Buffer loading...")