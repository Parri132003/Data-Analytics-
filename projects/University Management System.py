'''
UNIVERSITY MANAGEMENT using OOP ---> Classess -->University,Students
Faculty ,Departments
'''
class University:
    num_colleges = 0 #class variable
    def __init__(self,name):
        self.name = name
        self.departments = []
        University.num_colleges +=1 #increment class variable
    #Adding departments
    def add_department(self,department):
        self.departments.append(department)
    @classmethod
    def get_num_colleges(cls):
        return cls.num_colleges
univ = University("Andhra University")
print(univ.name)
print(univ.get_num_colleges())
(univ.add_department("MCA"))
print(univ.departments)

class Course:
    """Courses Class"""
    def __init__(self,course_id,name,credits):
        self.course_id = course_id
        self.name = name
        self.credits = credits
        self.students = []
        self.schedule = {}
    #now we will add the schedule
    def add_student(self,student):
        self.students.append(student)
    def set_schedule(self,schedule):
        self.schedule = schedule

class Student:
    """Student Class"""
    def __init__(self,student_id,name,major):
        self.student_id = student_id
        self.name = name
        self.major = major
        self.courses = []

    def enroll(self,course):
        self.courses.append(course)

    def view_schedule(self):
        print("Courses Schedule")
        for course in self.courses:
            print(f'{course.name} ({course.course_id}) : \
                  {course.credits} credits')
            #for each course we want to assign schedule
            for day,time in course.schedule.items():
                print(f" {day} : {time}")
            print()
class UndergraduateStudent(Student):
    def __init__(self,student_id,name,major,cgpa):
        super().__init__(student_id,name,major)
        self.cgpa = cgpa
    def view_schedule(self):
        super().view_schedule()
#in same way you can create for PGstudents
class Department:
    def __init__(self,name,university):
        self.name = name
        self.university = university
        self.courses= []
    #now let us add course details also
    def add_course(self,course):
        self.courses.append(course)
    @staticmethod
    def get_department_type():
        return "Academic Department"
class Faculty:
    def __init__(self,faculty_id,name,department):
        self.faculty_id = faculty_id
        self.name = name
        self.department = department
        self.courses = []
    def assign_course(self,course):
        self.courses.append(course)
    #then we can view student roaster
    def view_roaster(self):
        print("Student Roaster")
        for course in self.courses:
            print(f'{course.name} ({course.course_id}):')
            for student in course.students:
                print(f'{student.name} {student.student_id}')
            print()
    @classmethod
    def get_faculty_type(cls):
        return "Academic Faculty"
#Create Objects
university = University("Andhra University")
department = Department("MCA",university)
course1 = Course("MCA101","Python",5)
course1.set_schedule({"Monday":"9:00 AM - 11:00 AM",
                      "Wednesday":"2:00PM - 3:30PM"})
course2 = Course("MCA101","AI",university)
course2.set_schedule({"Monday":"1:00PM - 3:00 PM",
                      "Wednesday":"3:00Pm - 4:30PM"})
student1 = UndergraduateStudent("12356","Samitha","MCA",9.0)
student2 = Student("34123","Hemitha","OOPS")
faculty1 = Faculty("F12","Dr.Lavanya",department)
#perform operations
student1.enroll(course1)
student2.enroll(course2)
#assign course for the faculty
faculty1.assign_course(course1)
faculty1.view_roaster()
university.add_department(department)
department.add_course(course1)
department.add_course(course2)

#Final Print statements
print("Number of Colleges:",University.get_num_colleges())
print("Department Type:",Department.get_department_type())
print("Faculty Type:",Faculty.get_faculty_type())
student1.view_schedule()
student2.view_schedule()
faculty1.view_roaster()

#we need to chech students details and faculty details along with roaster
print(f'Student name is : {student1.name}')
student1.view_schedule()
student2.view_schedule() 















                








'''st1 = student('CGVI0140','madhu latha','DA')
print(st1.student_id)
print(st1.name)
print(st1.courses)
print(st1.courses)
c1 = course('DA1','Data Analysis',10)
print(c1.course_id)
u1 = University("lingaya's vidyapeeth")
u1.add_department(["Computer Science","Electronics"])
print(u1.departments)
'''




    
















































































































































