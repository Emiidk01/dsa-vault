"""
File: binary_search.py
Description: Binary Search implementation on a sorted array.
Complexity: O(log n)

Recipe / Steps:
1. Divide the unsorted array into two sub-arrays, half the size of the original
2. Continue to divide the subarrays as long as the current piece of the array has more than one element
3. Merge two subarrays together by always putting the lowest value first
4. Keep merging until there are no subarrays left.
"""

# 1. Divide the unsorted array into two sub-arrays, half the size of the original
input = [12, 2, 4, 3, 7, 1, 5]
half = len(input) // 2

print(f"Unsorted array: {input}")
print(f"Half: {half}")

left_array = input[:half]
right_array = input[half:]

print(left_array)
print(right_array)

# 2. Continue to divide the subarrays as long as the current piece of the array has more than one element



