class Student:
    def __int__(self):
        super().__init__()
        print("this is Student class constructor")
    def setStudentData(self,sname,city):
        self.sname=sname
        self.city=city

class Sport(Student):
    def __int__(self):
        super().__init__()
        print("this is Student class constructor")
    def setSportData(self,spname,fees):
        self.sname=spname
        self.fees=fees

class Result(Sport):
    def __int__(self):
            super().__init__()
            print("this is Student class constructor")
    def setResultData(self,grade,status):
         self.grade=grade
         self.status=status
    def show(self):
         print("Student Name...",self.sname)
         print("Student Name...",self.city)
         print("Student Name...",self.spname)
         print("Student Name...",self.fees)
         print("Student Name...",self.grade)
         print("Student Name...",self.status)

s2=Result()

sname=input("Enter Your Name : ")
city=input("Enter Your City : ")
spname=input("Enter Sport Name : ")
fees=int(input("Enter Fees : "))
grade=input("Enter Grade : ")
status=input("Enter Status : ")

s2.setStudentData(sname,city)
s2.setSportData(spname,fees)
s2.setResultData(grade,status)
s2.show()