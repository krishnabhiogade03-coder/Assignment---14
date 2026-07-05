import numpy as np

# Generate marks for 10 students and 5 subjects
marks = np.random.randint(30, 101, (10,5))

print("Student Marks:", marks)

# Total marks of each student
total = marks.sum(axis=1)

# Average marks of each student
average = marks.mean(axis=1)

print("\nTotal Marks:", total)

print("\nAverage Marks:", average)

# Highest scorer
highest = total.argmax()

# Lowest scorer
lowest = total.argmin()

print("\nHighest Scoring Student:", highest + 1)
print("Marks:", marks[highest])
print("Total:", total[highest])

print("\nLowest Scoring Student:", lowest + 1)
print("Marks:", marks[lowest])
print("Total:", total[lowest])

# Overall class statistics
print("\nClass Mean:", marks.mean())
print("Class Standard Deviation:", marks.std())

# Demonstrating reshape
reshaped = marks.reshape(5,10)

print("\nReshaped Array (5 x 10):", reshaped)

# Top 3 students based on total marks
top3 = np.argsort(total)[-3:]

print("\nTop 3 Students (Marks):", marks[top3])

# Comments:
# sum(axis=1) calculates total marks of each student.
# mean(axis=1) calculates average marks.
# argmax() finds highest scorer.
# argmin() finds lowest scorer.
# argsort() sorts totals and helps identify the top 3 students.