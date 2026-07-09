class Student:
    
    def __init__(self, name: str, email: str, grades: list[int]):
        
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grades: float):
        self.grades.append(grades)
        return f"Grade of {grades} added for {self.name}."

    def get_average(self):
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        return f"Student Name: {self.name}, Email: {self.email}, Grades: {self.grades}"
    
    def grades_tuple(self):
        return tuple(self.grades)

student_1 = Student("Doug", "doug@libertymutual.com", [85])
student_1.add_grade(95)
student_1.add_grade(88)
print(student_1.display_info())

avg_score = student_1.get_average()
print(f"{student_1.name}'s average score is: {avg_score:.2f}")

student_2 = Student("Flo", "flo@progressive.com", [90])

student_2.add_grade(85)
student_2.add_grade(92)
print(student_2.display_info())

avg_score = student_2.get_average()
print(f"{student_2.name}'s average score is: {avg_score:.2f}")

student_3 = Student("Jake", "jake@statefarm.com", [78])

student_3.add_grade(82)
student_3.add_grade(75)
print(student_3.display_info())

avg_score = student_3.get_average()
print(f"{student_3.name}'s average score is: {avg_score:.2f}")

student_list = [student_1, student_2, student_3]

unique_grades = {grade for student in student_list for grade in student.grades}

print(f"Unique Grades: {unique_grades}")

student_tuple = student_1.grades_tuple()
try:
    student_tuple[0] = 100
except TypeError as e:
    print("Tuples are immutable:", e)

student_dict = {student.email: student for student in student_list}

def get_student_by_email(email: str):
    return student_dict.get(email, None)

print("---Dictionary of Students---")
for email, student in student_dict.items():
    print(f"Email: {email}, Name: {student.name}")
    
    
for student in student_list:
    if student.grades:       
        student.grades.pop()
        
for student in student_list:
    if student.grades:
        first_grade = student.grades[0]
        last_grade = student.grades[-1]
        print(f"{student.name}: First={first_grade}, Last={last_grade}")
        
count = 0


for student in student_list:
    print(len(student.grades)) 
    
    for grade in student.grades:
        if grade > 90:
            count += 1
print(count)    
