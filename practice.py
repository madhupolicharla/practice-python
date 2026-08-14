def greet(name: str,age:int)->None:
    """just experimental with function"""
    print(f'Hello, {name}')
    print(f'age, {age} ')
print(greet.__name__)
print(greet.__doc__)
print(greet.__class__.__name__)
print(greet.__class__.__doc__)
print(greet.__closure__)
greet('Michael',21)
print(greet.__class__)
import time


def fun(x:int, y:int)->int:
    return x+y
print(fun("hello","hi"))

k=[12,36,8,9]
m=list(map(lambda x:x*x,k))
print(m)


n = [12, 15, 7, 18, 20, 21, 25]
k = list(filter(lambda x: (x%4 == 0) ^ (x % 5 == 0), n))
print(k)

def square(n):  # here we are declare the variable
    return n * n  # multip the variable
result = square(5)  # calling the function and assign the variable value
print(result)

n=[[1,2],[3,4],[5,6]]
r=list(map(lambda x:x.append(10),n))
print(n)
print(r)

d={"apple":100,"banana":40,"cherry":150}
k=list(filter(lambda x:d[x]>50,d))
print(k)

a=[1,2,3,4,5,6,7,8,9,10]
from functools import reduce
k=reduce(lambda x,y:x if x>y else y,a)
print(k)



def madhu(w):
    print("gone out")
    print(f"brought sweet with {w}")
    print("comeback")
madhu(50)


def function():
    print("hello")
function()
def function2(x):
    print(x*x)
function2(3)

def details(name,age,branc):
    print(f"name:{name}")
    print(f"age:{age}")
details("madhu",21)


def fun5(x,y=30):
    print(x,y)
fun5(10,20)
fun5(200)

def fun(a,b):
    a=sum(a)
    b=sum(b)
    print(f"list1 : {a}")
    print(f"list2 : {b}")
    print(f"total:{a}+{b}")
fun([1,2,4,5,6],[3,5,7,9,0])

def add(a,b):
    return a +b

result = add(10, 20)
print(result)


def test():
    print("Hello")
    return "hello"

result = test()
print("Returned value:", result)

def area_of_rectangle(length, width):
    return length * width
area = area_of_rectangle(6, 4)
print("area=", area)

def fun(a,b):
   def fun2():
       print("hello")
       print(a+b)
   return fun2()


fun(10, 20)
print(k)

def fun(x,y):
    z=[1,2,3]
    def fun2(a,b):
        print(a*y)
        print(b,z,sep="/n")
    return fun2()
k=fun(20,40)

def dec(func):
    def inner(n):
        print("starting this function")
        print(func.__name__)
        func(n)
        print("ending this function")
    return inner
@dec
def greet(name):
    print(f"hello {name}")
print(greet.__name__)
greet("madhu")

def fun(x):
    def fun2():
        print(x)
        print(x.__name__)
        x()
    return fun2

k = fun(fun10)
k()
print(k.__name__)
@fun
def fun3():
    print("World Hello")
fun10 = fun(fun10)
fun10()

def vaild(func):
    uns = []
    special_char = ['@',"!","#","$","%","^","&","*"]
    def inner(us,psd:str):
        if 8 <= len(psd) <= 15:
            k = list(filter(lambda x: x in special_char, psd))
            n = list(filter(lambda x: x.isdigit(), psd))
            up = list(filter(lambda x: x.isupper(), psd))
            print(k)
            print(n)
            print(up)

            if up and n and k:
                return func(us,psd)
            else:
                return "Invalid Password"
        else:
            return "Minimum length of the password is 8 characters"
    return inner


@vaild
def register(username,password):
    return f"{username}'s Register Successful"

print(register("praveen","Dhaya143$$"))

def Upper(x):
    for i in x:
        if i.isupper():
            return True
    return False

def vaild(func):
    uns = []
    special_char = ['@',"!","#","$","%","^","&","*"]
    def inner(us:str,psd:str,age:int):
        nonlocal uns
        if us not in uns:
            uns.append(us)
            if 8 <= len(psd) <= 15:
                k = list(filter(lambda x: x in special_char, psd))
                n = psd.isalnum()
                up = Upper(psd)
                print(k)
                print(n)
                print(up)

                if up and n and k:
                    if age >= 18:
                        return func(us,psd,age)
                    else:
                        return "Age must be greater than 17"
                else:
                    return "Invalid Password"
            else:
                return "Minimum length of the password is 8 characters"
        else:
            return "Username already exists"
    return inner


@vaild
def register(username,password,age):
    return f"{username}'s Register Successful"

print(register("praveen","Dhaya143$$",19))
print(register("praveen","Dhaya143$$",19))



import functools

def ann(func):
    @functools.wraps(func)
    def inner(x,y):
        # print(func.__name__)
        # print(func.__annotations__)
        # print(func.__doc__)
        print(x,y)
        return func(x,y)
    return inner


@ann
def fun(a:int,b:int) -> int:
    """Just adding a Doc for the function"""
    return a+b

print(fun(10,24))
print(fun.__name__)
print(fun.__annotations__)
print(fun.__doc__)

Timing decorator
def timer2(delay):
    def timer(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # start = time.asctime()
            start = time.time()
            print("Started: ", start)
            time.sleep(delay)
            print(f"Sum : {func(*args, **kwargs)}")
            # end = time.asctime().split()
            end = time.time()
            print(f"End : {end}")
            print("Time taken: ",end-start)
        return wrapper
    return timer

@timer2(0)
def add(x,y):
    """ This is a Doc String"""
    su = 0
    for i in range(1, x + y + 1):
        su += i
    return su

add(100000,200000)
print(add.__doc__)
print(time.asctime())
print(list(time.asctime().split()))
import functools
import time
def tim(delay=3):
    def dec(fn):
        @functools.wraps(fn)
        def indec(*args, **kwargs):
            print(f"Just adding {delay}sec Delay to start the function")
            print(f"Address inside Decorator : {fn}")
            time.sleep(delay)
            result = fn(*args,**kwargs)
            print("Execution Completed")
            return result
        print(f"Address fn: {fn}")
        print(f"Address indec : {indec}")
        return indec
    return dec

k = int(input("Enter Delay : "))
@tim(k)
def add(a,b,c):
    """ Just adding A DOC"""
    return a+b+c
print(f"Address add : {add}")
print(add(10,15,25))
print(add.__doc__)
del (k)


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        return self.marks > 40

student1 = Student("Alice", 75)
student2 = Student("Bob", 35)


for student in [student1, student2]:
    if student.is_passed():
        print(f"{student.name} has passed.")
    else:
        print(f"{student.name} has failed.")

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        return self.marks > 40


student1 = Student("Alice", 75)
student2 = Student("Bob", 35)

print(student1.name,"passed"if student1.is_passed()else"failed")
print(student2.name,"passed"if student2.is_passed()else"failed")

class Employee:
    company_name = "TechCorp"   # Class attribute

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name


# Create employee objects
emp1 = Employee("Alice")
emp2 = Employee("Bob")

# Before changing company name
print("Before changing company:")
print(emp1.name, "-", emp1.company_name)
print(emp2.name, "-", emp2.company_name)

# Change company name for all employees
Employee.change_company("InnovateTech")

# After changing company name
print("\nAfter changing company:")
print(emp1.name, "-", emp1.company_name)
print(emp2.name, "-", emp2.company_name)

class employee:
    company_name = "TechCorp"

    def __init__(self, name):
        self. name = name

    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name

e1 = employee("ravi")
e2=employee("priya")

print(e1.company_name)
print(e2.company_name)

employee. change_company("open ai")

print(e1.company_name)
print(e2.company_name)