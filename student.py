class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks
        self.total = sum(marks)
        self.percentage = self.total / len(marks)
        self.grade = self.calculate_grade()
        self.attendance = []
        self.friends = []

    def calculate_grade(self):
        if self.percentage >= 90:
            return "A"
        elif self.percentage >= 75:
            return "B"
        elif self.percentage >= 50:
            return "C"
        else:
            return "Fail"

    def to_dict(self):
        return {
            "name": self.name,
            "roll": self.roll,
            "marks": self.marks,
            "total": self.total,
            "percentage": self.percentage,
            "grade": self.grade,
            "attendance": self.attendance,
            "friends": self.friends
        }
