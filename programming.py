# a=int(input())
# b=int(input())
# sum=c=ac=0
# for i in range(a,b+1):
#     fc=0
#     for j in range(1,i+1):
#         if(i%j==0):
#             fc=fc+1
#     if(fc==2):
#         ac=ac+1
#         if(ac%2==0):
#             sum=sum+i
#             c=c+1
#             print(sum/c)

# n=int(input())
# while(n>0):
#     r=n%10
#     fc=0
#     for i in range(1,n+1):
#         if(r%i==0):
#             fc=fc+1
#     if(fc==2):
#         print(r)
#         n=n//10

# n=int(input())
# h=0
# while(n>0):
#     r=n%10
#     if(r>h):
#         h=r
#     n=n//10
# print(h)

# n=5
# a,b=0,1
# sum=count=0
# for i in range(1,n+1):
#     sum=sum+a
#     count=count+1
#     c=a+b
#     a=b
#     b=c
#     print(sum/n)


# n=5
# a,b=0,1
# ac=0
# for i in range(1,(n*2)+1):
#     ac=ac+1
#     if(ac%2==1):
#         print(a)
#     c=a+b
#     a=b
#     b=c

# n=666
# t=n
# rev=0
# while(n>0):
#     r=n%10
#     rev=rev*10+r
#     n=n//10
#     if(rev==t):
#         print(rev)

# n=153
# dc=sum=0
# t=n
# while(t>0):
#     dc=dc+1
#     t=t//10
# t=n
# while(t>0):
#     r=t%10
#     sum=sum+(r**dc)
#     t=t//10
#     if(sum==n):
#         print(sum)

n=153
dc=sum=0
t=n
while(t>0):
    dc=dc+1
    t=t//10
t=n
while(t>0):
    r=t%10
    sum=sum+(r**dc)
    t=t//10
    if(sum==n):
        print(n)
