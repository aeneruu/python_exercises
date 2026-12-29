#unpacking dictionaries
def fun(a, b, c):
    print(a, b, c)
# unpacking of dictionary
d = {'a':2, 'b':4, 'c':10}
fun(**d)

def fun1(**kwargs):
    for key in kwargs:
        print(f"{key}={kwargs[key]}")
fun1(name='Sam')

list1=[1, 2, 3]
list2=["skibidy"]
list3=list1+list2
print(list3)
