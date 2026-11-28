class Parent:
    def setParentData(self,pname):
        self.pname=pname
class child1(Parent):
    def setChildData(self,cname1):
        self.cname1=cname1
    def display(self):
        print(self.cname1+" "+self.pname)
class child2(Parent):
    def setChild2Data(self,cname2):
        self.cname2=cname2
    def display(self):
        print(self.cname2+" "+self.pname)

c1=child1()
pname=input("Enter Parent Name : ")
cname1=input("Enter Child Name : ")

c1.setParentData(pname)
c1.setChildData(cname1)

c2=child2()
cname2=input("Enter Child Name : ")

c2.setParentData(pname)
c2.setChild2Data(cname2)

c1.display()
c2.display()