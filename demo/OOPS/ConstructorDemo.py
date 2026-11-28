class ConstructorDemo:
    x=0
    def __int__(self,x):
        print("constructor is called")
        self.x=x
    def printData(self):
        print("class Attributes x Value is..",ConstructorDemo.x)
        print("Instance Attributes x Value is",self.x)
    def oddEven(self):
        if(self.x%2==0):
            print(self.x,"is an even number")
        else:
            print(self.x,"is an odd number")

c1=ConstructorDemo(10)
c1.printData()
c1.oddEven()