#1-m
class Student:
    def __init__(self, name, grade):
        self.name = name
        self._grade = grade
        
    def get_grade(self):
        return self._grade
    
    def set_grade(self, grade):
        self._grade = grade
        
s1 = Student("John", 90)
print(s1.get_grade())

res = s1.get_grade()
print(res)

s1.get_grade()
