# Marks Calculator Program

marks = []

for i in range(5):
    mark = int(input(f"Enter marks of student {i+1}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("\n--- Results ---")
print("Total Marks :", total)
print("Average Marks :", average)
print("Highest Marks :", highest)
print("Lowest Marks :", lowest)