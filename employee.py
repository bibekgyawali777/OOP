
class Employee:

    def __init__(self, name, salary):
        self.name= name
        self.salary=salary

    def display(self):
        print("employee name : ", self.name)
        print("employee salary : ",self.salary)

name= input("enter employee nmae : ")
salary=float(input("enetr employee salary : "))

emp=Employee(name,salary)
emp.display()
