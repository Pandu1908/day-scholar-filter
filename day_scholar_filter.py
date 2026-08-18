class Student:
    def __init__(self, name, is_day_scholar):
        self.name = name
        self.is_day_scholar = is_day_scholar

# Create a list of students in the class
class_students = [
    Student("Alice", True),
    Student("Bob", False),
    Student("Charlie", True),
    Student("Diana", False)
]

# Get names of day scholars using list comprehension
day_scholars = [s.name for s in class_students if s.is_day_scholar]

print("Day Scholars:", day_scholars)
