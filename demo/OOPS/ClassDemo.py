class Student:
    def setStudData(self,rollno,name):
        print("hello")
        self.rollno=rollno
        self.name=name
    def displayStudentData(self):
        print("rollno is.. ",self.rollno)
        print("name is.. ",self.name)

s1=Student()
rno=int(input("enter rollno = "))
name=input("enter name = ")
s1.setStudData(rno,name)
s1.displayStudentData()