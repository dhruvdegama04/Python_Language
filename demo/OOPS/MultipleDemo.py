class Company:
    def setCompanyData(self,cname,address):
        self.cname=cname
        self.address=address

class Employee(Company):
    def setEmployeeData(self,ename,city):
        self.ename=ename
        self.city=city

class Department(Company):
    def setDepartmentData(self,dname,noofyear):
        self.dname=dname
        self.noofyear=noofyear

class Account(Employee,Company):
    def setAccountData(self,salary,da,hra,pf):
        self.salary=salary
        self.da=da
        self.hra=hra
        self.pf=pf

    def calcSalary(self):
        self.netsalary=self.salary+self.da+self.hra+self.pf;

    def display(self):
        print("Cname is ",self.cname)
        print("address is ",self.address)
        print("ename is ",self.ename)
        print("city is ",self.city)
        print("dname is ",self.dname)
        print("noofyear is ",self.noofyear)
        print("salary is ",self.salary)
        print("da is ",self.da)
        print("hra is ",self.hra)
        print("hra is ",self.hra)
        print("netsalary is ",self.netsalary)

a1=Account();
a1.setCompanyData("Tops","Iscon")
a1.setEmployeeData("Dhruv","Ahemdabad")
a1.setDepartmentData("IT","6year")
a1.setAccountData(10000,5000,2500,2500)
a1.calcSalary()
a1.display()