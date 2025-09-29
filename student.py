# student.py
def add_student(name, roll):
    if not name:
        return "Error: Name cannot be empty"
    print(f"Added student: {name}, Roll: {roll}")
    return f"Student {name} added successfully"