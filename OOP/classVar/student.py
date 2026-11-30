class student:
    Year = 2026  ##accessable to all the variables of the class
    num = 0
    def __init__(self,name,age):
        self.name = name
        self.age = age
        student.num += 1    
    