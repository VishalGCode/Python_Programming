from abc import abstractmethod
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def get_details(self):
        pass

class student(person):
    #private aatribute marks as constructor and compare 2 students based on marks 
    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.__marks = marks
    #method add marks,calulate avg,and get details
    def add_marks(self, marks):
        self.__marks += marks
    def cal_avg(self):
        return self.__marks / 5
    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Marks: {self.__marks}"

class professor(person):
    #private aatribute salary overide get details and method assign_course
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.__salary = salary
    def assign_course(self, course):
        self.course = course
    def get_details(self):  
        return f"Name: {self.name}, Age: {self.age}, Salary: {self.__salary}, Course: {getattr(self, 'course', 'N/A')}"
    
class reserchers:
    #private aatribute research_area and method publish_paper
    def __init__(self, name, age, research_area):
        super().__init__(name, age)
        self.__research_area = research_area
    def publish_paper(self, paper_title):
        self.paper_title = paper_title
    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Research Area: {self.__research_area}, Paper Title: {getattr(self, 'paper_title', 'N/A')}"

#multiple inheritence create class researche_professor that inherits from both professor and reserchers
class research_professor(professor, reserchers):
    def __init__(self, name, age, salary, research_area):
        professor.__init__(self, name, age, salary)
        reserchers.__init__(self, name, age, research_area)
    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Salary: {self._professor__salary}, Research Area: {self._reserchers__research_area}, Course: {getattr(self, 'course', 'N/A')}, Paper Title: {getattr(self, 'paper_title', 'N/A')}"


class course:
    #attributes course code name and list of enrollred students and method enroll_student
    def __init__(self, course_code, course_name):
        self.course_code = course_code
        self.course_name = course_name
        self.enrolled_students = []
    def enroll_student(self, student):
        self.enrolled_students.append(student)