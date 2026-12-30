students = [
    ("Ali Rezaei", 18.5),
    ("Sara Mohammadi", 17.0),
    ("Reza Karimi", 19.25),
    ("Mina Ahmadi", 16.75),
    ("Hossein Sadeghi", 14.0),
]

# Part A: create grades.txt and write name:grade per line using writelines
try:
    with open("grades.txt", "w") as file:
        lines = []
        for name, grade in students:
            lines.append(name + ":" + str(grade) + "\n")
        file.writelines(lines)
    print("File grades.txt created successfully.")
except PermissionError:
    print("Error: permission denied while writing grades.txt.")
except OSError as e:
    print("Error: could not write grades.txt:", e)

# Part B: read all lines with readlines, split name and grade, display names only
try:
    with open("grades.txt", "r") as file:
        lines = file.readlines()

    print("Student names:")
    for line in lines:
        line = line.strip()
        if line == "":
            continue
        name, grade = line.split(":", 1)
        print(name)
except FileNotFoundError:
    print("Error: grades.txt file was not found.")
except PermissionError:
    print("Error: permission denied while reading grades.txt.")
except ValueError:
    print("Error: invalid data format in grades.txt.")
except OSError as e:
    print("Error: could not read grades.txt:", e)
except Exception as e:
    print("Unexpected error:", e)