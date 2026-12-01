from Student import Student


class StudentManager:
    def __init__(self):
        self.student_list = []

    def generate_id(self):
        """Auto-increment ID: max existing ID + 1 (starts at 1)."""
        max_id = 0
        for student in self.student_list:
            if student._id > max_id:
                max_id = student._id
        return max_id + 1

    def student_count(self):
        return len(self.student_list)

    def add_student(self):
        student_id = self.generate_id()
        name = input("Enter student name: ")
        sex = input("Enter student gender: ")
        major = input("Enter student major: ")
        gpa = float(input("Enter student GPA (scale of 10): "))
        student = Student(student_id, name, sex, major, gpa)
        self.classify_academic_rank(student)
        self.student_list.append(student)

    def update_student(self, student_id):
        student = self.find_by_id(student_id)
        if student is not None:
            student._name = input("Enter student name: ")
            student._sex = input("Enter student gender: ")
            student._major = input("Enter student major: ")
            student._gpa = float(input("Enter student GPA (scale of 10): "))
            self.classify_academic_rank(student)
        else:
            print("Student with ID = {} does not exist.".format(student_id))

    def sort_by_id(self):
        self.student_list.sort(key=lambda x: x._id, reverse=False)

    def sort_by_name(self):
        self.student_list.sort(key=lambda x: x._name, reverse=False)

    def sort_by_gpa(self):
        self.student_list.sort(key=lambda x: x._gpa, reverse=False)

    def sort_by_major(self):
        self.student_list.sort(key=lambda x: x._major, reverse=False)

    def find_by_id(self, student_id):
        for student in self.student_list:
            if student._id == student_id:
                return student
        return None

    def find_by_name(self, keyword):
        results = []
        for student in self.student_list:
            if keyword.upper() in student._name.upper():
                results.append(student)
        return results

    def delete_by_id(self, student_id):
        student = self.find_by_id(student_id)
        if student is not None:
            self.student_list.remove(student)
            return True
        return False

    def classify_academic_rank(self, student):
        if student._gpa >= 8:
            student._academic_rank = "Excellent"
        elif student._gpa >= 6.5:
            student._academic_rank = "Good"
        elif student._gpa >= 5:
            student._academic_rank = "Average"
        else:
            student._academic_rank = "Poor"

    def show_students(self, students):
        print("{:<8} {:<18} {:<8} {:<10} {:<8} {:<10}".format(
            "ID", "Name", "Gender", "Major", "GPA", "Rank"))
        if len(students) > 0:
            for student in students:
                print("{:<8} {:<18} {:<8} {:<10} {:<8} {:<10}".format(
                    student._id, student._name, student._sex,
                    student._major, student._gpa, student._academic_rank))
        print("\n")

    def get_student_list(self):
        return self.student_list
