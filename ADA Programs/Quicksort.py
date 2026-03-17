import random
import time
import matplotlib.pyplot as plt
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot=arr[0]
        left=[x for x in arr[1:] if x <= pivot]
        right=[x for x in arr[1:] if x > pivot]
        return quicksort(left) + [pivot] + quicksort(right)
# Values of n (> 5000)
sizes = [5000, 7000, 9000, 11000, 13000]
times = []
for n in sizes:
    data= [random.randint(1, 100000) for i in range(n)]
    start_time = time.time()
    sorted_data = quicksort(data)
    end_time = time.time()
    elapsed_time = end_time - start_time
    times.append(elapsed_time)
    print(f"n = {n}, Time Taken = {elapsed_time:.4f} seconds")
# Plotting the graph
plt.plot(sizes, times, marker='o')
plt.xlabel("Number of Elements (n)")
plt.ylabel("Time Taken (seconds)")
plt.title("Quicksort: Time Complexity")
plt.show()