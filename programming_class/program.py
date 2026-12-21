import imcpackage.imc as imclib
from imcpackage.imc import location as loc
from imcpackage.timing import timing
from imcpackage.timing import average_timing

# from imcpackage.imc import * #dangerous, bad practice, may override print etc.
def sum_of_square(n):
    total=0
    for i in range(n):
        total+=i*i
    return total

# def dummy():
    # return (sum_of_square(10_000_000))

def main():
    average_timing(lambda:sum_of_square(10_000_000))

    # imclib.greet_student("Stefan")
    #
    # location()#this is as if we have ran defined this here
    # loc()
    # timing(dummy) #we need to pass a function name without calling it, we either use dummy or a lambda function
    # timing(lambda: sum_of_square(10_000_000))
# if __name__=="__main__":
#     print("__name__ in program.py is ", __name__)#always the first program we rn automatically __name__=__main__
#     print("Hello from program!")
#
main()
#importing module for example math module WILL BE IN THE PROGRAMMING EXAM https://docs.python.org/3/