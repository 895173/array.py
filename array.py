import sys

if len(sys.argv) == 2:
    array = [None] * 11
    array[10] = sys.argv[1]
    print("Array with argument stored at index 10:", array)
else:
    array = [1, 2, 3, 9, 7, 10, 5]
    sum_of_elements = sum(array)
    print("Sum of array elements:", sum_of_elements)
    avg_of_elements = sum_of_elements / len(array)
    print("Average of array elements:", avg_of_elements)
    print("Max element:", max(array))
    print("Min element:", min(array))