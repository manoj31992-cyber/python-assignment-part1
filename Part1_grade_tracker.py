# ============================================================
# Student Grade Tracker
# ============================================================

# -------------------------------------------------------
# TASK 1 — Data Parsing & Profile Cleaning
# -------------------------------------------------------

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    name = student["name"].strip().title()
    roll = int(student["roll"])
    marks = [int(m) for m in student["marks_str"].split(", ")]

    cleaned = {"name": name, "roll": roll, "marks": marks}
    cleaned_students.append(cleaned)

    words = name.split()
    is_valid = all(word.isalpha() for word in words)
    validity = "✓ Valid name" if is_valid else "✗ Invalid name"

    print("================================")
    print(f"Student : {name}  {validity}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("================================")

# Find student with roll 103 and print ALL CAPS and lowercase
for s in cleaned_students:
    if s["roll"] == 103:
        print(f"\nRoll 103 name in ALL CAPS : {s['name'].upper()}")
        print(f"Roll 103 name in lowercase : {s['name'].lower()}")
        break


# -------------------------------------------------------
# TASK 2 — Marks Analysis Using Loops & Conditionals
# -------------------------------------------------------

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print(f"\n--- Marks Analysis for {student_name} ---\n")

def get_grade(m):
    if m >= 90:
        return "A+"
    elif m >= 80:
        return "A"
    elif m >= 70:
        return "B"
    elif m >= 60:
        return "C"
    else:
        return "F"

for sub, mark in zip(subjects, marks):
    print(f"{sub}: {mark} — Grade: {get_grade(mark)}")

total = sum(marks)
average = round(total / len(marks), 2)
highest_idx = marks.index(max(marks))
lowest_idx = marks.index(min(marks))

print(f"\nTotal Marks   : {total}")
print(f"Average Marks : {average}")
print(f"Highest       : {subjects[highest_idx]} ({marks[highest_idx]})")
print(f"Lowest        : {subjects[lowest_idx]} ({marks[lowest_idx]})")

# While loop — simulate marks-entry
print("\n--- Add New Subjects (type 'done' to stop) ---")
new_count = 0

while True:
    sub_name = input("Enter subject name (or 'done' to stop): ")
    if sub_name.lower() == "done":
        break

    mark_input = input(f"Enter marks for {sub_name} (0-100): ")

    try:
        new_mark = int(mark_input)
        if 0 <= new_mark <= 100:
            subjects.append(sub_name)
            marks.append(new_mark)
            new_count += 1
        else:
            print("⚠ Warning: Marks must be between 0 and 100. Not added.")
    except ValueError:
        print("⚠ Warning: Invalid input — not a number. Not added.")

updated_avg = round(sum(marks) / len(marks), 2)
print(f"\nNew subjects added : {new_count}")
print(f"Updated Average    : {updated_avg}")


# -------------------------------------------------------
# TASK 3 — Class Performance Summary
# -------------------------------------------------------

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

passed = 0
failed = 0
all_averages = []
topper_name = ""
topper_avg = 0

for name, marks_list in class_data:
    avg = round(sum(marks_list) / len(marks_list), 2)
    status = "Pass" if avg >= 60 else "Fail"

    if status == "Pass":
        passed += 1
    else:
        failed += 1

    all_averages.append(avg)

    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

    print(f"{name:<18}| {avg:^7} | {status}")

class_avg = round(sum(all_averages) / len(all_averages), 2)

print(f"\nStudents Passed : {passed}")
print(f"Students Failed : {failed}")
print(f"Class Topper    : {topper_name} ({topper_avg})")
print(f"Class Average   : {class_avg}")


# -------------------------------------------------------
# TASK 4 — String Manipulation Utility
# -------------------------------------------------------

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strip whitespace
clean_essay = essay.strip()
print(f"\nStep 1 — Stripped:\n{clean_essay}")

# Step 2: Title Case
print(f"\nStep 2 — Title Case:\n{clean_essay.title()}")

# Step 3: Count "python"
count = clean_essay.count("python")
print(f"\nStep 3 — 'python' appears {count} time(s)")

# Step 4: Replace "python" with "Python 🐍"
replaced = clean_essay.replace("python", "Python 🐍")
print(f"\nStep 4 — Replaced:\n{replaced}")

# Step 5: Split into sentences
sentences = clean_essay.split(". ")
print(f"\nStep 5 — Sentences list:\n{sentences}")

# Step 6: Print numbered sentences
print("\nStep 6 — Numbered sentences:")
for i, sentence in enumerate(sentences, 1):
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")