'''Define an abstract class InformationDisplay with an abstract method display_info().
Implement a concrete class Student that inherits from InformationDisplay. 
The Student class should have attributes name and age, and it should implement the function display_info() and print the name and age.
'''

# solution

class InformationDisplay(ABC):
#Complete the code
    @abstractmethod
    def display_info():
        pass 

class Student(InformationDisplay):
#Complete the code
    def __init__(self , name , age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")




# Taking input
name = input()
age = input()

# Creating a Student object
student = Student(name, age)

# Displaying student information
student.display_info()
