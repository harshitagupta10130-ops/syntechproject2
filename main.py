import json

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def __str__(self):
        return "ID: " + self.student_id + ", Name: " + self.name + ", Grade: " + self.grade


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_data()

    # Add student
    def add_student(self, student):
        for s in self.students:
            if s.student_id == student.student_id:
                print("Student with this ID already exists.")
                return

        self.students.append(student)
        self.save_data()
        print("Student added successfully.")

    # View students
    def list_students(self):
        if len(self.students) == 0:
            print("No students found.")
        else:
            print("\nStudent List:")
            for s in self.students:
                print(s)

    # Delete student
    def delete_student(self, student_id):
        found = False
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                found = True
                break

        if found:
            self.save_data()
            print("Student deleted successfully.")
        else:
            print("Student not found.")

    # Update student
    def update_student(self, student_id, name, grade):
        found = False
        for s in self.students:
            if s.student_id == student_id:
                s.name = name
                s.grade = grade
                found = True
                break

        if found:
            self.save_data()
            print("Student updated successfully.")
        else:
            print("Student not found.")

    # Save data
    def save_data(self):
        f = open("students.json", "w")
        data = []
        for s in self.students:
            data.append({
                "id": s.student_id,
                "name": s.name,
                "grade": s.grade
            })
        json.dump(data, f, indent=4)
        f.close()

    # Load data
    def load_data(self):
        try:
            f = open("students.json", "r")
            data = json.load(f)
            f.close()

            for item in data:
                s = Student(item["id"], item["name"], item["grade"])
                self.students.append(s)

        except:
            self.students = []


# -------- Input Validation Functions --------

def get_valid_id():
    while True:
        sid = input("Enter Id: ").strip()
        if sid == "":
            print("Id cannot be empty.")
        else:
            return sid

def get_valid_name():
    while True:
        name = input("Enter Name: ").strip()
        if name == "":
            print("Name cannot be empty.")
        else:
            return name

def get_valid_grade():
    while True:
        grade = input("Enter Grade: ").strip()
        if grade == "":
            print("Grade cannot be empty.")
        elif not grade.isdigit():
            print("Grade should be a number.")
        else:
            return grade


# ------- Main Menu --------
def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Manager =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            sid = get_valid_id()
            name = get_valid_name()
            grade = get_valid_grade()
            student = Student(sid, name, grade)
            manager.add_student(student)

        elif choice == "2":
            manager.list_students()

        elif choice == "3":
            sid = get_valid_id()
            name = get_valid_name()
            grade = get_valid_grade()
            manager.update_student(sid, name, grade)

        elif choice == "4":
            sid = get_valid_id()
            manager.delete_student(sid)

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()