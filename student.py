
class Student:

    def __init__(self,name,id,fee=20000):
        self.name=name
        self.id=id
        self.fee=fee

    def display_details(self):
        print("student name",self.name)
        print("student id",self.id)
        print("student fee",self.fee)

    def advance_payment(self,amt):
        self.fee -= amt
        print(self.fee)

        
abc=Student("bibek",18)
abc.display_details()
abc.advance_payment(5000)
abc.display_details


