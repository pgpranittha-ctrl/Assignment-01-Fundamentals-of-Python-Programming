# Q2.py
# Student Marks Analysis

marks = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks)

# Display both collections and their data types.
print("List:", marks)
print("List data type:", type(marks))
print("Tuple:", marks_tuple)
print("Tuple data type:", type(marks_tuple))

# Find the highest and lowest marks using built-in operations.
print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))

# Count students scoring at least 40 without using a loop.
students_at_least_40 = (
    (marks[0] >= 40) + (marks[1] >= 40) + (marks[2] >= 40)
    + (marks[3] >= 40) + (marks[4] >= 40)
)
print("Students scoring at least 40:", students_at_least_40)

# Check every mark's range explicitly, without using a loop.
all_marks_valid = (
    0 <= marks[0] <= 100 and 0 <= marks[1] <= 100
    and 0 <= marks[2] <= 100 and 0 <= marks[3] <= 100
    and 0 <= marks[4] <= 100
)
print("All marks are valid:", all_marks_valid)

# Lists are mutable, so an element can be changed.
marks[0] = 85
print("Modified list:", marks)

# Tuples are immutable. Uncommenting the next line raises a TypeError:
# marks_tuple[0] = 85
print("Tuple remains unchanged:", marks_tuple)

# Expected key results: Highest = 92; Lowest = 35;
# At least 40 = 4; All marks valid = True.
