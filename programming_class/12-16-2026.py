#9.1
#func(base, exp) returns base^exp
def func(base, exp):
    if exp==0:
        return 1
    else:
        return base*func(base, exp-1)

# print(func(2, 4))

#9.2
def sumOfDigits(n):
    if n<10:
        return n
    else:
        return n%10 + sumOfDigits(n//10)
# print(sumOfDigits(356))

#9.3 print n from n to n

def printDown(n):
    if n==0:
        return print(0)

    else:
        print(n, end=",  ")
        return printDown(n-1)

# printDown(5)


#task 9.4
students = [{"name":"Saint", "age":"25"},
 {"name":"Watson", "age":"35"},
 {"name":"Karlson", "age":"21"},
 {"name":"Kenzo", "age":"15"},
 {"name":"Kylie", "age":"19"},
 {"name":"Elijah", "age":"20"},
 {"name":"Mason", "age":"21"},
 {"name":"Logan", "age":"21"},
 {"name":"James", "age":"24"},
 {"name":"Oliver", "age":"21"},
 {"name":"Liam", "age":"24"}]

# print(max(students, key= lambda student: student["age"])["name"])

points = [(12, 3), (4, 3), (6, 5), (3, 8),
              (42, 3), (2, 7), (1, 0), (3, 4),
              (15, 6), (3, 7), (5, 9), (8, 8),
              (12, 2), (4, 2), (6, 5), (3, 4),
              (15, 3), (4, 6), (6, 3), (3, 8)]

y= sorted(points, key= lambda x: (x[1]**2 + (x[0]**2))**0.5)
print(y)

pointsxy=[x+y for x, y in points]

l5=["34", "56", "53"]
[int (x) for x in l5]
list (map(int, l5))

map(lambda x:x["name"], students)


