# k=[12,36,8,9]
# m=list(map(lambda x:x+x,k))
# print(m)
#
# n = [12, 15, 7, 18, 20, 21, 25]
# k = list(filter(lambda x: (x%3 == 0) ^ (x % 5 == 0), n))
# print(k)
#
# a=[1,2,3,4]
# from functools import reduce
# k=reduce(lambda x,y: x+y,a,10 ) # intial_value must be last after declare the variable
# print(k)
#
# n=[[1,2],[3,4],[5,6]]
# r=list(map(lambda x:x.append(10),n))
# print(r)
# print(n)

# n=[[1,2],[3,4],[5,6]]
# r=list(map(lambda x:x.append(10),n))
# print(r)
# print(n)

# d={"apple":100,"banana":40,"cherry":150}
# k=list(filter(lambda x:d[x]>50,d))
# print(k)
#
# a=[1,2,3,4,5,6,7,8,9,10]
# k=reduce(lambda x,y:x if x>y else y,a)
# print(k)
#
# a="qwert"
# m=list(filter(lambda x: x not in "aeiouAEIOU" ,a))
# print(m)
# d=''.join(m)
# print(d)
#
# a=['p','y','t','h','o','n']
# n=reduce(lambda x,y:x+y,a)
# print(n)


def vaild(func):
    uns = []
    age=[]
    special_char = ['@',"!","#","$","%","^","&","*"]
    def inner(us,psd:int,str):
        if 8 <= len(psd) <= 15:
            k = list(filter(lambda x: x in special_char, psd))
            n = list(filter(lambda x: x.isdigit(), psd))
            up = list(filter(lambda x: x.isupper(), psd))
            print(k)
            print(n)
            print(up)
            k = list(filter(lambda x: x in special_char, us))
            n = list(filter(lambda x: x.isdigit(), us))
            up = list(filter(lambda x: x.isupper(), us))
            print(k)
            print(n)
            print(up)
            n = list(filter(lambda x: x.isdigit(), age))
            print(n)
            if (18<= len(age) >=60):
                print()
                return age

            elif up and n and k:
                return func(us,psd,age)
            else:
                return "Invalid Password"
        else:
            return "Minimum length of the password is 8 characters"
    return inneryff


@vaild
def register(username,password,age):
    return f"{username}'s Register Successful"

print(register("praveen","Dhaya143$$",54))



