"""
GradeBook Analyzer - Mini Project
Author: Ankit Sangwan
roll no. :2501010165
Date :26 september 2025
"""

import csv
import statistics

# -----------------------------------------------------------
# TASK 3: STATISTICAL FUNCTIONS
# -----------------------------------------------------------

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    max_name = max(marks_dict, key=marks_dict.get)
    return max_name, marks_dict[max_name]

def find_min_score(marks_dict):
    min_name = min(marks_dict, key=marks_dict.get)
    return min_name, marks_dict[min_name]

# -----------------------------------------------------------
# TASK 4: GRADE ASSIGNMENT
# -----------------------------------------------------------

def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

def grade_distribution(grades):
    dist = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades.values():
        dist[g] += 1
    return dist

# -----------------------------------------------------------
# TASK 5: PASS / FAIL LIST COMPREHENSION
# -----------------------------------------------------------

def get_pass_fail(marks_dict):
    passed = [name for name, m in marks_dict.items() if m >= 40]
    failed = [name for name, m in marks_dict.items() if m < 40]
    return passed, failed

# -----------------------------------------------------------
# TASK 2: DATA INPUT (MANUAL / CSV)
# -----------------------------------------------------------

def manual_data_entry():
    marks = {}
    n = int(input("Enter number of students: "))
    for _ in range(n):
        name = input("Student name: ")
        score = int(input("Marks: "))
        marks[name] = score
    return marks

def load_csv_data():
    marks = {}
    file_name = input("Enter CSV file name (with .csv): ")
    try:
        with open(file_name, "r") as f:
            reader = csv.reader(f)
            next(reader)  # Skip header
            for row in reader:
                name, score = row
                marks[name] = int(score)
    except:
        print("Error loading CSV!")
    return marks

# -----------------------------------------------------------
# TASK 6: RESULTS TABLE
# -----------------------------------------------------------

def print_table(marks, grades):
    print("\n--------------------------------------------")
    print("Name\t\tMarks\tGrade")
    print("--------------------------------------------")
    for name in marks:
        print(f"{name:15} {marks[name]:5}   {grades[name]}")
    print("--------------------------------------------")

# -----------------------------------------------------------
# MAIN PROGRAM LOOP
# -----------------------------------------------------------

def main():
    print("\n============================================")
    print("        WELCOME TO GRADEBOOK ANALYZER")
    print("============================================")

    while True:
        print("\nChoose Input Method:")
        print("1. Manual Input")
        print("2. Load CSV File")
        print("3. Exit Program")

        choice = input("Enter choice: ")

        if choice == "1":
            marks = manual_data_entry()

        elif choice == "2":
            marks = load_csv_data()

        elif choice == "3":
            print("Thanks for using GradeBook Analyzer!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        if not marks:
            print("No data loaded!")
            continue

        # STATISTICS
        avg = calculate_average(marks)
        med = calculate_median(marks)
        max_name, max_score = find_max_score(marks)
        min_name, min_score = find_min_score(marks)

        # GRADES
        grades = assign_grades(marks)
        dist = grade_distribution(grades)

        # PASS / FAIL
        passed, failed = get_pass_fail(marks)

        # PRINT RESULTS
        print_table(marks, grades)

        print(f"\nAverage Marks: {avg:.2f}")
        print(f"Median Marks: {med}")
        print(f"Highest Score: {max_name} ({max_score})")
        print(f"Lowest Score: {min_name} ({min_score})")

        print("\nGrade Distribution:")
        for g, c in dist.items():
            print(f"Grade {g}: {c} students")

        print(f"\nPassed ({len(passed)}): {passed}")
        print(f"Failed ({len(failed)}): {failed}")

        print("\nAnalysis Completed!\n")

# Start Program
if _name_ == "_main_":
    main()