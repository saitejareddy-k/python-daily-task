# grade_utils.py

def calculate_average(scores):
    """Returns the average of a list of numbers."""
    if not scores:
        return 0
    return sum(scores) / len(scores)

def get_letter_grade(avg):
    """Returns a letter grade based on the numeric average."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    return "F"

# main.py
import os               # Built-in module for file/system checks
import grade_utils      # Custom user-defined module

FILENAME = "student_report.txt"

# --- 1. Standard Console I/O ---
student_name = input("Enter student name: ")
raw_scores = input("Enter test scores separated by spaces (e.g., 85 90 78): ")

# Convert input string into a list of floats
scores = [float(s) for s in raw_scores.split()]

# Use functions from the custom module
avg = grade_utils.calculate_average(scores)
grade = grade_utils.get_letter_grade(avg)

# --- 2. File I/O (Writing) ---
# 'w' mode creates the file or overwrites it; 'with' automatically closes it
with open(FILENAME, "w") as file:
    file.write(f"Student Name: {student_name}\n")
    file.write(f"Scores: {scores}\n")
    file.write(f"Average: {avg:.2f}\n")
    file.write(f"Final Grade: {grade}\n")

print(f"\nReport successfully saved to {FILENAME}!\n")

# --- 3. File I/O (Reading) ---
# Verify the file exists using the built-in 'os' module before reading
if os.path.exists(FILENAME):
    print("--- Reading Saved File ---")
    with open(FILENAME, "r") as file:
        content = file.read()
        print(content)
