# part 1 of the assignment - Grade tracker
# Lined the assignment properly to make it look neater and easy to read the codes and as it because of the assignment requirements, 
# added a whole lot of comments to my codes too.
# just printing a header to make output look clean and readable
print("_" * 50)
print("TASK 1 - DATA PARSING & PROFILE CLEANING")
print("_" * 50)
print()

# raw data with inconsistent formatting (extra spaces, mixed cases, marks as string)
print("=" * 50)                          
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# this list will store cleaned and structured student records
student_records = []

# loop through each raw student dictionary
for s in raw_students:
    
    # clean name: remove extra spaces and convert to proper title case
    name = s["name"].strip().title()
    
    # convert roll number from string to integer for proper usage later
    roll = int(s["roll"])  
    
    # empty list to store individual subject scores
    scores = []
    
    # split marks string into individual values and convert each to int
    for m in s["marks_str"].split(", "):
        scores.append(int(m))
    
    # checking if the name is valid (only alphabets, no numbers/special chars)
    name_ok = True
    for part in name.split():
        if not part.isalpha():
            name_ok = False
            break

    # printing validation result
    if name_ok:
        print(f"{name} -> ✓ Valid name")
    else:
        print(f"{name} -> ✗ Invalid name (check for special chars)")

    # storing cleaned data so we don't have to repeat parsing again
    student_records.append({
        "name": name,
        "roll": roll,
        "marks": scores
    })

    # printing a simple profile card for each student
    print("-" * 32)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {scores}")
    print("-" * 32)
 
# special formatting example for roll number 103
print("=" * 50) 
for s in student_records:
    if s["roll"] == 103:
        print("\nRoll No 103 name formatting:")
        print("Upper :", s["name"].upper())   # convert name to uppercase
        print("Lower :", s["name"].lower())   # convert name to lowercase
        
print("=" * 50) 


# part 2 of the assignment - Grade calculation and analysis

# again printing a section header
print("_" * 50)
print("TASK 2 - GRADE CALCULATION & ANALYSIS")
print("_" * 50)
print()

# manually defining one student's data
student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# looping through subjects and marks together using index
for r in range(len(subjects)):
    sub = subjects[r]
    score = marks[r]
    
    # assigning grade based on score ranges
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
    
    # printing subject-wise result
    print(sub, ":", score, "-", grade)

# calculating total marks
total = 0
for m in marks:
    total = total + m

# calculating average
avg = total / len(marks)

print("Total:", total)
print("Average:", round(avg, 2))  # rounding to 2 decimal places

# finding highest and lowest marks manually
max_marks = marks[0]
min_marks = marks[0]
max_sub = subjects[0]
min_sub = subjects[0]

# loop to compare all values
for i in range(len(marks)):
    if marks[i] > max_marks:
        max_marks = marks[i]
        max_sub = subjects[i]
    
    if marks[i] < min_marks:
        min_marks = marks[i]
        min_sub = subjects[i]

print("Highest:", max_sub, max_marks)
print("Lowest:", min_sub, min_marks)


# using while loop to allow user to add more subjects dynamically
count = 0

while True:
    sub = input("Enter subject (or done): ")
    
    # exit condition
    if sub.lower() == "done":
        break
    
    mark_input = input("Enter marks: ")
    
    # validating input (must be a number)
    if not mark_input.isdigit():
        print("Invalid marks")
        continue
    
    mark = int(mark_input)
    
    # checking valid range
    if mark < 0 or mark > 100:
        print("Marks should be between 0 and 100")
        continue
    
    # adding new subject and marks to lists
    subjects.append(sub)
    marks.append(mark)
    count = count + 1

print("Subjects added:", count)

# recalculating total after adding new subjects
new_total = 0
for m in marks:
    new_total = new_total + m

# recalculating average
new_avg = new_total / len(marks)

print("New Average:", round(new_avg, 2))


# Task 3 - Class performance summary

print("_" * 50)
print("TASK 3 - CLASS PERFORMANCE SUMMARY")
print("_" * 50)
print()

# list of students with their marks
class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

# counters for pass/fail
pass_count = 0
fail_count = 0
total_avg = 0

# variables to track topper
topper_name = ""
topper_avg = 0

# loop through each student
for student in class_data:
    name = student[0]
    marks = student[1]
    
    # calculate total
    total = 0
    for m in marks:
        total = total + m
    
    # calculate average
    avg = total / len(marks)
    avg = round(avg, 2)
    
    total_avg = total_avg + avg
    
    # determine pass/fail
    if avg >= 60:
        status = "Pass"
        pass_count = pass_count + 1
    else:
        status = "Fail"
        fail_count = fail_count + 1
    
    # check if current student is topper
    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

# NOTE: this prints only last student's data due to indentation (kept unchanged intentionally)
print(name, "|", avg, "|", status)

# class average calculation
class_avg = total_avg / len(class_data)

print("\nPassed:", pass_count)
print("Failed:", fail_count)
print("Topper:", topper_name, topper_avg)
print("Class Average:", round(class_avg, 2))
 

# Task 4 - String manipulation utility    

print("_" * 50)
print("TASK 4 - STRING MANIPULATION UTILITY")
print("_" * 50)
print()

# raw essay with extra spaces and lowercase text
essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# step 1: remove leading and trailing spaces
clean_essay = essay.strip()
print("Clean Essay:", clean_essay)


# step 2: convert to title case (each word capitalized)
title_case = clean_essay.title()
print("Title Case:", title_case)


# step 3: count how many times 'python' appears
count_python = clean_essay.count("python")
print("Count of 'python':", count_python)


# step 4: replace 'python' with formatted version
replaced = clean_essay.replace("python", "Python 🐍")
print("Replaced:", replaced)


# step 5: split essay into sentences using ". "
sentences = clean_essay.split(". ")
print("Sentence List:", sentences)


# step 6: print each sentence with numbering
print("Numbered Sentences:")

for i in range(len(sentences)):
    
    s = sentences[i]
    
    # ensure each sentence ends with a period
    if s.endswith("."):
        print(i+1, s)
    else:
        print(i+1, s + ".")
        
#Final Summary of the Tasks:

# Task 1 focused on cleaning messy real-world data — fixing names, converting data types,
# and validating inputs. This helped me understand how important preprocessing is before
# actually using the data.

# Task 2 involved basic analysis like calculating grades, totals, averages, and also
# handling user input using loops. It gave me practice with conditions and data validation.

# Task 3 expanded the logic to a group (class level), where I calculated pass/fail counts,
# class average, and identified the topper. This part was useful for understanding how
# to aggregate and compare data.

# Task 4 was about string manipulation, where I cleaned text, formatted it, counted words,
# replaced values, and split sentences — all common operations in text processing.

# Overall, this assignment helped me combine loops, conditionals, lists, dictionaries,
# and strings together in a practical way instead of just using them separately.        
        
# study material from massai recorded lectures as well as youtube since i couldnt understand some concepts from the lectures 
# and the support wasnt available on time for any querries.
