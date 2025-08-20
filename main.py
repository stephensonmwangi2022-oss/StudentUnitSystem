class Student:
    def __init__(self,name):
        self.name=name.title()
        self.units=[]
    def enroll(self,unit):
        self.units.append(unit)
        unit.students.append(self)
    def __str__(self):
        return f"{self.name} is enrolled in {[unit.name for unit in self.units]}"
class Unit:
    def __init__(self,name):
        self.name=name.title()
        self.students=[]
    def __str__(self):
        return f"{self.name} has students {[student.name for student in self.students]}"

student1=Student("stephenson karugo mwangi")
student2=Student("Antony karanja mwangi")
unit1=Unit("scientific computing")
unit2=Unit("ODE 1")
unit3=Unit("ODE 2")
unit4=Unit("probability and statistics IV")
student1.enroll(unit1)
student1.enroll(unit2)
student1.enroll(unit3)
student2.enroll(unit1)
student2.enroll(unit2)
student2.enroll(unit4)
for student in [student1, student2]:
    print(student)
for unit in [unit1, unit2, unit3, unit4]:
    print(unit)

