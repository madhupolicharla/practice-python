# def dec(func):
#     def inner(n):
#         print("starting this function")
#         print(func.__name__)
#         func(n)
#         print("ending this function")
#     return inner
# @dec
# def greet(name):
#     print(f"hello {name}")
# print(greet.__name__)
# greet("madhu")
#
def fun(x):
    def fun2():
        print(x)
        print(x.__name__)
        x()
    return fun2

k = fun(fun3)
k()
print(k.__name__)
@fun
def fun3():
    print("World Hello")
fun3 = fun(fun3)
fun3()



