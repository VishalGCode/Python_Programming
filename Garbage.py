# create an abstract base class person (attributes name age id and method get details abstract class)
from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name, country, dob, personid):
        self.name = name
        self.age = 2024 - int(dob.split('-')[0])
        self.personid = personid
    @abstractmethod
    def get_details(self):
        pass

# create a class student that inherits from person and implements the private attributes __marks add_marks(subject,marks), calculate abg and get details and overload>opertator to compare two students based on ab marks
class Student(Person):
    def __init__(self, name, country, dob, personid):
        super().__init__(name, country, dob, personid)
        self.__marks = {}
    
    def __marks(self):
        return self.__marks
    
    def add_marks(self, subject, marks):
    



    
