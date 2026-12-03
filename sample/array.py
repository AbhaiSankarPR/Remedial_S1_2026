num = [10, 20, 30, 40, 50]
print("Original list:", num)

# Replace 2 elements (indices 1 & 2) with 3 elements -> list expands
num[1:3] = [23, 27, 28]
print("After num[1:3] = [23, 27, 28]:", num)  # [10, 23, 27, 28, 40, 50]

# Replace 2 elements (indices 1 & 2) with 1 element -> list shrinks
# (Wrapped in brackets so Python treats it as an iterable)
num[1:3] = [68]
print("After num[1:3] = [68]:", num)          # [10, 68, 28, 40, 50]

# ==========================================
# 3. Related List Operations (Module 2)
# ==========================================
# Insert without deleting (empty slice)
num[2:2] = [99]
print("After inserting 99 at index 2:", num)

# Delete a slice using an empty list
num[1:3] = []
print("After deleting indices 1 to 2:", num)

# Common list methods
num.append(60)       # Adds 60 to the end
num.insert(0, 5)     # Inserts 5 at the start
num.sort()           # Sorts in ascending order
print("Final sorted list:", num)