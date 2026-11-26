'''
day 32(22/09/26)

Nested loop: pattern problem-->aquare,rectangle,number grid, number pattern
right  angled triangle patter

for i in range(5):
    for j in range(i+1):
        #print(f'i= {i},j={j}')
         print('*',end=' ')
    print()

* 
* * 
* * * 
* * * * 
* * * * * 

* * * * * 
* * * * 
* * * 
* * 
* 
star pyramid pattern:
for i in range(5):
    for j in range(5-i):
        #print(f'i= {i},j={j}')
         print('*',end=' ')
    print()

#star pyramid pattern:
#lets assume we take number of rows
rows=5
for i in range(1,rows+1):
    #print spaces
    for j in range(rows-i):
        print(" ",end='')
    #print starts
    for j in range(i):
        print('*',end=' ')
    print()
       
    * 
   * * 
  * * * 
 * * * * 
* * * * * 
# home task (Diamond)

num=1
for i in range(4):
    for j in range(i+1):
    #print(f'i= {i},j={j}')
         print(num,end=' ')
         num=num+1
    print()

1 
2 3 
4 5 6 
7 8 9 10 

for i in range(4):
    for j in range(i+1):
        #print(f'i= {i},j={j}')
         print(chr(65+i),end=' ')
    print()
A 
B B 
C C C 
D D D D 

char=65
for i in range(4):
    for j in range(i+1):
       #print(f'i= {i},j={i}')
     print(chr(char),end=' ')
     char=char+1
    print()
A 
B C 
D E F 
G H I J 

for i in range(5):
    for j in range(i + 1):
        print(i, end=' ')
    print()
0 
1 1 
2 2 2 
3 3 3 3 
4 4 4 4 4 

# home task (Diamond)pattern start pyramid combine with inverted star pyramid

#datatypes,operators,control block,exception handling,file handling
#procedure oriented programming -> functions -> a function is a block
# of code that performs a specific task,we have keyword def
#user defined function,built-in function,anonymous function,recursive
#functions


syntax:

def fname(parameters): #functn defn
    """DOC string(describe your function)"""
    statement(s)...
    ........             #body of the function
    ........
    returns value(s)......
fname(args) #function call

def intro():
    """Intro to functions"""
    return "Hope you are learning and enjoying the journey"
    return "Hope you are learning and enjoying the journey","hey hai samitha"
print(intro())
-----------------------------------------------------------------------------
#positional Arguments,keyword Arguments,Default Arguments,
#variable length arguments,keywords variable length arguments

def add(a,b):
    """simple addition function"""
    return a+b
print(add(5,7))
print(add('codegnan','python'))#concatenation
print(add([1,2,3][8,9,89]))#merging
c.d = map(int(input("Enter the values").split(','))
print(add(c,d))
#print(add(9,8,9,4)) raises TypeError as positional arguments didnot match

#positional Arguments --> order of arguments in function definition  and
          #function call should match

#keyword arguments --> name of the arguments should match


def grocery(item,price):
    """keyword arguments usage"""
    print(f'item is{item}')
    print(f'price is{price}')
grocery("milk",35)
print(grocery(price=45,item="bread"))#it also returns none as nothing to be
                                    #printed
#grocery("jam',100,2)#in this case positional arguments fails as we have one
#2 arguments in function definition

#default arguments --> we can make any numberof arguments as default
# but we have a thumbrule --->only first argument cannot be default
#non default arguments follows default argument

#der grocery (item ,price=30):
#def grocery(item="milk",price): raise error
def grocery (item="milk",price):
    """keyword arguments usage"""
    print(f'items is{items}')
    print(f'price is{price}')
grocery("milk",35)
grocery("bread")
grocery()
===============================================================
'''
# home task (Diamond)pattern start pyramid combine with inverted star pyramid
n = 4

for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)

   *
  * * 
 * * * 
* * * * 
 * * * 
  * * 
   * 











































































