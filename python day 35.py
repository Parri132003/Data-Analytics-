'''

Functions ----> user defined functions,Built-in functions,Anonymous functions
(lambda keyword), Recursive function

Anonymous functions ----->Nameless function(Helper functions)
we define them by using lambda keyword

syntax :  lambda arg(s)  : expression

#create a function to cal the area of rectangle where length and breadth are
#7,4
def rectangle(l,b):
    """Area of rectangle"""
    return l*b
print(rectangle(7,4))
print("Area of Rectangle is" ,rectangle(7,4))

#same using anonymous function

area = lambda l,b : l*b
print(area(7,4))
print(type(area))

#find the area of square with side value as 5

area = lambda side : side**2
print(area(5))

#social media user login user first name last name ---> full name

fname,lname = input('Enter the names').split(',')
#print(fname,lname)
full_name = lambda fname,lname : fname.title().strip()+" "+lname.title().strip()
print(full_name(fname,lname))

#accepting input from user and find even or odd

n = int(input("Enter a number:"))
result = lambda n :"Even" if n%2==0 else "odd"
result1 = lambda n :n**2 if n%2==0 else n**3
print(result(n))
print("New Result is ",result1(n))

names = ['cogegnan','python','saketh','DAata','java']
g = lambda X :X  in names
h = lambda X : len(X) in names # check for len(object) in the collection
o = lambda X :len(X)
print(g('python'))
print(h('codegnan'))
print(o('saketh'))

#filter(),map(),reduce()

#filter() -----> we want to specific filtered result
data = [1,3,4,5,24,12,36,3]
#filter only even numbers from list
new_data = list(filter(lambda X:X%2==0,data))
print(new_data)

#try above using user defined function with a for loop..
data = [1, 3, 4, 5, 24, 12, 36, 3]

def even_numbers(data):
    new_data = []
    
    for x in data:
        if x % 2 == 0:
            new_data.append(x)
    
    return new_data

print(even_numbers(data))

#filter desired names from list
names = ['saketh','python','akash','neha','sameer']
new_names = list(filter(lambda i:len(i)>=6,names))
print(new_names)

#map()  ---> it will apply logic for each value (Google Maps)
lst = list(mao(int,input("Enter the Values").split(',')))
print(list)
data = [1,3,5,7,-23]
print(data)
final = list(map(lambda X,Y:X+Y,list,data)) #it automatically maps the length
print(final)

prices = [2000,2500,1500,4500,3000]
#discount of 10% for every price
disc_prices = list(map(lambda price:(price -price *0.1),prices))
print(disc_prices)

#reduce ---> functools
#reduce ---> it will check for logic and make it to a single value
import functools
from functools import reduce
result = reduce(lambda X,Y:X*Y,[12,3,4,5,6])
print(result)
f = reduce(lambda X,Y:X+Y,[12,3,4,5,6])
print(f)

#TASK : try above two cases using Functions

#Recursive Functions : Afunction can call itself
#Factorial,Fibonacci,Sum of numbers.......
#recursive functions ---->basecase (it tells when to stop the recursion)
#                    ---->recursive case(it tells how to start recursion) 
def func():
    """docstring"""
    if base:#base case
        return
    func() #recursive case
func()

def test():
    """testing"""
    return test() #we missed out basse case
print(test())

#let's link above case to fuctorial
#5! --> 5 *(5-1) *(5-2)*(5-3) *(5-4)*1

n = int(inpiut("Enter the value:"))
def fact(n):
    """Factorial"""
    if n == 0 or n ==1:
        return 1
    elif n < 0:
        return "Input must be greater than 1"
    else:
        return n * fact(n-1)
print(fact(n))

#Functions are first class objects
#function can pass another function as a argument
#function can return another function
#function can be inside another function
#function can call itself
'''
from functools import reduce

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

f1 = reduce(add, [2, 3, 4, 5, 6])
print(f1)

f2 = reduce(subtract, [12, 3, 4, 5, 6])
print(f2)















