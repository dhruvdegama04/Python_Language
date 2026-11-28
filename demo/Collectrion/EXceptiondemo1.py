try:
    a=int(input("enter no 1 = "))
    b=int(input("enter no 2 = "))
    c=a/b
    print("your devision is ...",c)
    print("your programn complate")
except ZeroDivisionError as e1:
    print("Zero ")