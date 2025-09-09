# Student Grade Calculator 
marks = []

# Loop for entering the marks for 5 subjects
for i in range(1,6):
    score = float(input(f"Enter marks for Subject {i}: "))
    marks.append(score)

# Calculate the total and average
total = sum(marks)
average = total / len(marks)

# Grading the student based on percentage
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "F"

# Prints the result 
print("\n--- Result ---")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
