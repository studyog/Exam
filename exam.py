import csv
import uuid
import datetime
import time
import random
import math

quotes = [
    "The only way to do great work is to love what you do - Steve Jobs.",
    "Don't stop when you're tired, stop when you're done - David Goggins",
"It always seems impossible until it's done. - Nelson Mandela",
    "The harder you work for something, the greater you'll feel when you achieve it."
]

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        self.percentage = self.calc_percentage()
        self.grade = self.assign_grade()
        self.uuid = str(uuid.uuid4())
        self.timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    def calc_percentage(self):
        return round((self.marks / 500) * 100, 2)
    def assign_grade(self):
        if self.percentage >= 80:
            return 'A'
        elif self.percentage >= 70:
            return 'B'
        elif self.percentage >= 60:
            return 'C'
        elif self.percentage >= 50:
            return 'D'
        else:
            return 'F'
    def display(self):
        print("Name :", self.name)
        print("Roll No:", self.roll_no)
        print("Marks  :", self.marks, "/ 500")
        print("Percentage:", str(self.percentage) + "%")
        print("Grade:", self.grade)
        print("ID:", self.uuid[:10])

def save_to_file(students, filename='students.csv'):
    with open(filename, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Name', 'Roll No', 'Marks', 'Percentage', 'Grade', 'ID', 'Timestamp'])
        for s in students:
            w.writerow([s.name, s.roll_no, s.marks, s.percentage, s.grade, s.uuid, s.timestamp])
def load_from_file(filename='students.csv'):
    students = []
    try:
        with open(filename, 'r') as f:
            r = csv.reader(f)
            next(r)
            for row in r:
                s = Student(row[0], int(row[1]), int(row[2]))
                s.percentage = float(row[3])
                s.grade = row[4]
                s.uuid = row[5]
                s.timestamp = row[6]
                students.append(s)
    except:
        pass
    return students

def filter_students(students, grade):
    return [s for s in students if s.grade.upper() == grade.upper()]

def add_student():
    while True:
        name = input("Enter student name: ").strip()
        if len(name) == 0:
            print("[Error] Name cannot be empty.")
            continue
        try:
            roll_no = int(input("Enter roll number: ").strip())
            if roll_no < 0:
                print("[Error] Invalid roll number.")
                continue
        except:
            print("[Error] Enter a number for roll number.")
            continue
        try:
            marks = input("Enter total marks obtained (out of 500): ").strip()
            marks = int(marks)
            if marks < 0 or marks > 500:
                print("[Error] Invalid marks! Please enter numeric marks between 0 and 500.")
                continue
        except:
            print("[Error] Invalid input! Please enter numeric marks between 0 and 500.")
            continue
        s = Student(name, roll_no, marks)
        print("\nStudent data recorded successfully!")
        print("Generated Student ID:", s.uuid)
        print("Certificate Timestamp:", s.timestamp)
        time.sleep(1)
        print("\n====== PERFORMANCE CERTIFICATE ======")
        print("Student Name :", s.name)
        print("Roll Number  :", s.roll_no)
        print("Marks        :", s.marks, "/ 500")
        print("Percentage   :", str(s.percentage) + "%")
        print("Grade        :", s.grade)
        print("\nMotivational Quote:")
        print('"' + random.choice(quotes) + '"')
        time.sleep(1)
        return s

def show_all(students):
    print("\n========= ALL STUDENT RECORDS =========\n")
    for i, s in enumerate(students):
        print(str(i+1)+".")
        s.display()
        print()
    print("="*40)

def main():
    students = load_from_file()
    while True:
        print("\n==== Student Record & Certificate Generator ====")
        print("[MENU]")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Filter Students by Grade")
        print("4. Exit")
        try:
            ch = int(input("Enter your choice (1-4): ").strip())
        except:
            print("[Error] Enter a number between 1 and 4.")
            continue
        if ch == 1:
            s = add_student()
            students.append(s)
            save_to_file(students)
            print("\nRecord has been saved to 'students.csv'")
            print("Returning to Main Menu...")
            time.sleep(1)
        elif ch == 2:
            show_all(students)
        elif ch == 3:
            grade = input("Enter grade to filter (A/B/C/D/F): ").strip()
            fstudents = filter_students(students, grade)
            print("\nStudents with Grade", grade.upper() + ":")
            for s in fstudents:
                print(s.name, "| Roll No:", s.roll_no, "|", str(s.percentage)+"%", "| ID:", s.uuid[:10])
            print("-------------------------------------------")
            print("Returning to Main Menu...")
            time.sleep(1)
        elif ch == 4:
            save_to_file(students)
            print("Thank you for using the Student Record & Certificate Generator!")
            print("All records are safely saved to 'students.csv'")
            print("thanks for visiting come again ")
            break
        else:
            print("[Error] Invalid option.")

if __name__ == "__main__":
    main()
