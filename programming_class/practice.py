# #unpacking dictionaries
# def fun(a, b, c):
#     print(a, b, c)
# # unpacking of dictionary
# d = {'a':2, 'b':4, 'c':10}
# fun(**d)
#
# def fun1(**kwargs):
#     for key in kwargs:
#         print(f"{key}={kwargs[key]}")
# fun1(name='Sam')
#
# list1=[1, 2, 3]
# list2=["skibidy"]
# list3=list1+list2
# print(list3)
from pprint import pprint
from traceback import print_tb

from urllib3.util.connection import allowed_gai_family

# #3.2 common elements between lists
# a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
# b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
# c=[]
# for element in a:
#     if element in b:
#         c.append(element)
#
# c=set(c)
# print(c)

# #3.3
# list1 = ["M", "na", "i", "Ke"]
# list2 = ["y", "me", "s", "lly"]
# list3=[]
# for i in range(0, len(list1)):
#     list3.append(list1[i]+list2[i])
# print(list3)

#3.4
# list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
# list2 = ["h", "i", "j"]
#
# first_character_sublist=list2[0]
# before_character=chr(ord(first_character_sublist)-1) #find the character after which the sublist has to be input
#
# def insert_after(lst, sublist, target):
#     i=0
#     while i<len(lst):
#         if lst[i]==target:
#             lst.insert(i+1, sublist)
#             return True
#         elif isinstance(lst[i], list):
#             if insert_after(lst[i], sublist, target):
#                 return True
#         i+=1
#     return False
#
# insert_after(list1, list2, before_character)
# print(list1)

#392 thousand sum of all odd squares
#get all odd squares so we only
# sum=0
# for n in range(1, 392000):
#     if n%2==1:
#         sum=sum+n**2
# print(sum)

# n! means n×(n−1)×⋯×3×2×1.
# For example, 10! = 10×9×⋯×3×2×1= 3628800,
# and the sum of the digits in the
# number 10! is 3+6+2+8+8+0+0=27.
# Find the sum of the digits in the number 100

#find factorial
#find sum of factorial numbers

# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
#
#
# def sum_int(fct):
#     if fct<10:
#         return fct
#     else:
#         return fct%10+sum_int(fct//10)
#
# print(sum_int(factorial(100)))

#3.6 tic tac toe

# allowed = ["x", "o", "_"]
#
# def is_valid(game):
#     if len(game) != 9:
#         return False
#     for ch in game:
#         if ch.lower() not in allowed:
#             return False
#     return True
# game = input("input game: ").lower()
# while not is_valid(game):
#     game = input("please input valid game: ").lower()
#
#
# win=[[0, 4, 8], [2, 3, 6], [0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8]]
#
# def win_check(combinations):
#     for combination in combinations:
#         a, b, c = combination
#         if game[a]==game[b]==game[c]!="_":
#             print(f"{game[a].upper()} has won the game!")
#             return True
#
#     print("Draw")
#     return False
#
# win_check(win)
# #
# sudoku ='''
# 859612437
# 723854169
# 164379528
# 986147352
# 375268914
# 241593786
# 432981675
# 617425893
# 598736241'''
#
# fake_sudoku='''
# 889612437
# 723854169
# 164379528
# 986147352
# 375268914
# 241593786
# 432981675
# 617425893
# 598736241'''
#
# def find_columns(rows):
#     sudoku_columns=[]
#     sudoku_columns_collection=[]
#     for i in range(0,9):
#         for line in rows:
#             sudoku_columns.append(line[i])
#     sudoku_columns="".join(sudoku_columns)
#     for j in range(0, 9):
#         single_column=sudoku_columns[j*9:(j+1)*9]
#         sudoku_columns_collection.append(single_column)
#     return sudoku_columns_collection
#
# def find_box(rows):
#     sudoku_box=[]
#     sudoku_box_collection=[]
#     for k in range(0,3):
#         for line in rows:
#             sudoku_box.append(line[k*3:(k+1)*3])
#     sudoku_box="".join(sudoku_box)
#     print(sudoku_box)
#     for l in range(0, 9):
#         single_box = sudoku_box[l * 9:(l + 1) * 9]
#         sudoku_box_collection.append(single_box)
#     return sudoku_box_collection
#
#
# sudoku_lines=sudoku.strip().split("\n")
# sudoku_columns=find_columns(sudoku_lines)
# sudoku_box=find_box(sudoku_lines)
#
# print(sudoku_lines)
# print(sudoku_columns)
# print(sudoku_box)
#
# def win_check(items):
#     for element in items:
#         if len(set(element)) != 9:
#             print(f"Faulty element {element}")
#             return False
#     return True   # only after ALL elements passed
#
# if win_check(sudoku_lines) and win_check(sudoku_columns) and win_check(sudoku_box):
#     print("Win!")
# else:
#     print("Invalid")

import re
pieces = re.findall("[A-Z][a-z]?|[0-9]+", "C12H10ClN2O5S")
print (pieces)