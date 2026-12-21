#Task 1: The function returns s string of name chosen by user, greeting and punctuation. Punctuation and greeting have a base value: "Hello","!", if theyre not specified they will return this value.
# def greet(name, greeting = "Hello", punctuation = "!"):
#     return name+","+greeting+punctuation #here we used "+" to connect the string variables, we couldve also used f"{name},{greeting}{punctuation}", which has the same result
#
# print(greet("Ada"))
# print(greet("Bob", "good morning"))
# print(greet("Bob", punctuation="."))


#Task 2: Sum to n, user inputs n>=0 and the program returns the sum of all numbers from 1 to n
# def sum (n):
#     sum = 0
#     while n > 0:
#         sum = sum + n
#         n = n-1
#     return sum
# print(sum(0))

#Task 3:
# def divide(a, b):
#     return a//b, a%b
#
# divide(17,5)


#Task 4:Counting even numbers:
# def count_even(numbers):
#     count=0
#     for n in numbers:
#         if n%2==0:
#             count+=1
#     print (count)
#     return
# count_even([])

#Task 5:Enter score and the program returns your grade. Do not use elif.
# score = int(input())
# def grade(score): #here we do NOT have to use AND, because python reads this line by line, and if one condition is fulfilled, it executes return, which returns a grade and exits the value
#     if score >= 90:
#         return 1
#     if score >=80:
#         return 2
#     if score >=70:
#         return 3
#     if score >=60:
#         return 4
#     else:
#         return 5
# print(grade(score))
#
# def grade(score): #here we HAVE to use intervals to specify, because the function grade(score) will go through every single line before it ends
#     if score >= 90:
#         print(1)
#     if score >=80 and score <90:
#         print(2)
#     if score >=70 and score <80:
#         print(3)
#     if score >=60 and score <70:
#         print(4)
#     else:
#         print(5)
#
# def grade(score):
#    grading={
#         90:1,
#         80:2,
#         70:3,
#         60:4,
#         0:5
#      }
#    for key in grading: #we are going to be iterating throught the keys (lowest score needed for each grade) of the dictionary and comparing them with our score
#          if score >= key:
#             print( grading[key]) #we only use print to check whether it works, in the test you actually only need ot use return grading[key]
#             return
# grade(0)

#Task 6:
# def count_vowels(text):
#     vowels=["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
#     count=0
#     for ch in text:
#         if ch in vowels:
#             count+=1
#     print(count)
#     return
# count_vowels("genz amish")

#other solution
# def distance(p1, p2):
#     x1, y1 = p1
#     x2, y2 = p2
#     print(((x2-x1)**2 + (y2-y1)**2)**0.5)
#     return
# distance((1,2),(4,6))

#Task 7:
# def power(base, exponent=2):
#     total=1
#     for i in range(exponent+0):
#         total=total*base
#     return total

#Task 8:
# def filter_multiples(numbers, d):
#     divisible_numbers=[]
#     for n in numbers:
#         if n%d==0:
#             divisible_numbers.append(n)
#     print(divisible_numbers)
# filter_multiples([1, 2, 3, 4, 5, 6], 3)

#Task 9:
# def distance(p1, p2):
#     x=p2[0]-p1[0]
#     y=p2[1]-p1[1]
#     distance= (x**2+y**2)**0.5
#     print(str(distance))
#     return
#
# distance((1,2),(4,6))

#Task 10: Square, sum of square
# def square(x):
#     return x**2
#
# def sum_of_squares(numbers):
#     total = 0
#     for i in numbers:
#         total = square(i) + total
#     print(total)
#     return
# sum_of_squares([1, 2, 3])

#Task 11
# def sum_range(end, start=1, step=1):
#     sum=0
#     while start<=end:
#         sum=start+sum
#         start=start+step
#     print(sum)
# sum_range(10, 2, 2)

#Task 12
# def digit_sum(n):
#     sum=0
#     while n>0:
#         sum=(sum+n%10)
#         n=n//10
#     print(sum)
# digit_sum(1234)

#Task 13
# def factorial(n):
#     factorial=1
#     while n>0:
#         factorial=factorial*n
#         n=n-1
#     print(factorial)
#     return
# factorial(0)

#Task 14
def initials(name):
    result = ""
    for part in name.split():
        print(part)
        result = result + part[0].upper() + "."
    print(result)
    return
# initials("ada lovelace")
# initials("Adam Mathinson Turing")
# initials("")


#Task 15: domain of and email adress
# def email_domain(email):
#     i=0
#     for ch in email:
#         i=i+1
#         if ch == "@":
#             return email[i:]
#         return ""
# email_domain("fenikova.kati@gmail.com")

#Task 16
def min_max(numbers):
    min=numbers[0]
    max=numbers[0]
    for n in numbers:
        if n<min:
            min=n
        if n>max:
            max=n
    return (min, max)
# min_max([1,3,4,5])

#Task 17
def longest_word(sentence):
    words=sentence.split()
    longest=""
    for word in words:
        if len(word)>len(longest):
            longest=word
    print(longest)
# longest_word("")

#Task 18
def reverse_words(sentence):
    reversed_words=[]
    for word in sentence.split():
       reversed_words.insert(0, word)
    print(" ".join(reversed_words))

# reverse_words("gen z amish")

#Task 19
def is_anagram(word1, word2):
    if sorted(word1.lower())==sorted(word2.lower()):
        print(True)
    else:
        print(False)
# is_anagram("genz", "zeng")

#Task 20
def passed_students(grades, limit):
        passed=[]
        for name, points in grades.items():
            if points>=limit:
                passed.append(name)
        print(passed)

# passed_students({"Ben":90, "Ana":80, "Cy":65}, 70)

#Task 21
def total_price(cart, prices):
    sum=0
    for item in cart:
        sum=sum+prices[item]
    print(sum)
prices = {"apple": 1, "bread": 3, "milk": 2}
# total_price(["apple", "milk", "apple"], prices)

#Task 22
# def invert_dict():


# invert_dict({"a": 1, "b": 2})



#Task34
def is_leap_year(year):
    if year % 400 == 0:
        return True


    if year % 100 == 0:
        return False
    return year % 4 == 0


def days_in_february(year):
    if is_leap_year(year):
        return 29
    return 28

is_leap_year(2024)