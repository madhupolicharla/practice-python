


sales=[
        {"item":"pen", "price":10, "qty":5},
        {"item":"bag", "price":500, "qty":0},
        {"item":"book", "price":120, "qty":3},
        {"item":"eraser", "price": 5, "qty":10}
      ]
k=list(map( lambda x:x,{price*qty}.sales))
print(k)


from functools import reduce
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
largest = reduce(lambda x, y: x if x > y else y, numbers)
print("Largest number is:", largest)





