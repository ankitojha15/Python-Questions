''' Statement: A university wants to automate their admission process. Students are admitted based on the marks scored in the qualifying exam. A student is identified by student id, age and marks in qualifying exam. Data are valid, if:

Age is greater than 20
Marks is between 0 and 100 (both inclusive)
A student qualifies for admission, if

Age and marks are valid and
Marks is 65 or more
Write a python program to represent the students seeking admission in the university. The details of student class are given below.

Attribute :
student_id
marks
age

Methods
(public)
_init_()
Create and initialize all instance variables to None
If data is valid, return true. Else, return false
check_qualification Validate marks and age.
• If valid, check if marks is 65 or more.
• If so return true
• Else return false
• Else return false
Include setter methods for all instance variables to set its values

validate_marks)

validate_age)

setter methods

getter methods
Include getter methods for all instance variables to get its values. '''

# solution

#Code here

class University:

  def __init__(self):
    self.__student_id = None
    self.__marks = None
    self.__age = None

  def validate_marks(self):
    if self.__marks >= 0 and self.__marks <= 100:
      return True
    return False
  
  def validate_age(self):
    if self.__age > 20:
      return True
    else:
      return False
    
  def check_eligibilty(self):
      if self.validate_age()  and self.validate_marks() :
        if self.__marks >= 65:
          return True
        else:
          return False
      return False
# setters
  def set_marks(self,marks):
    self.__marks = marks
  
  def set_age(self,age):
    self.__age = age
  
  def set_id(self,id):
    self.__student_id = id

# getters
  def get_id(self):
    return self.__student_id
  
  def get_marks(self):
    return self.__marks
  
  def get_age(self):
    return self.__age

  
student1 = University()
student2 = University()

student1.set_marks(66)
student1.set_id(1)
student1.set_age(45)

student2.set_marks(64)
student2.set_id(1)
student2.set_age(45)

print(student2.check_eligibilty())
print(student1.get_id())
print(student2.get_marks())
print(student1.get_age())
