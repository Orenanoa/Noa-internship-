class Student:
    def __init__(self,student_id, name):
        self.student_id = student_id
        self.name = name
        self.is_present = False

    def mark_present(self):
        self.is_present = True

    def mark_absent(self):
        self.is_present = False

    def get_status(self):
        if self.is_present:
            return "Present"
        else:
            return "Absent"

class AttendanceRegister:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def mark_attendance(self, student_id, is_present):
        for student in self.students:
            if student.student_id == student_id:
                if is_present:
                    student.mark_present()
                else:
                    student.mark_absent()

    def show_attendance(self):
        for student in self.students:
            print(f"Student ID: {student.student_id}| Name: {student.name}| Status: {student.get_status()}")

    def total_present(self):
        count = 0
        for student in self.students:
            if student.is_present:
                count += 1
        return count

    def total_absent(self):
        count = 0
        for student in self.students:
            if not student.is_present:
                count += 1
        return count



register = AttendanceRegister()


s1 = Student(1, "Aisha")
s2 = Student(2, "Musa")
s3 = Student(3, "Fatima")
s4 = Student(4, "Ahmad")
s5 = Student(5, "Zainab")


register.add_student(s1)
register.add_student(s2)
register.add_student(s3)
register.add_student(s4)
register.add_student(s5)

# Mark Attendance
register.mark_attendance(1, True)
register.mark_attendance(2, False)
register.mark_attendance(3, True)
register.mark_attendance(4, True)
register.mark_attendance(5, False)

# Display Attendance
register.show_attendance()

print("\nTotal Present:", register.total_present())
print("Total Absent:", register.total_absent())