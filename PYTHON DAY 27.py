'''
DAY 27(15/09/26)

INPUT FORMATTING: accept input from user
INTEGER,FLOAT,STRING,COMMA SEPARATED VALUES,SPACE SEPAEATED VALUES.

#input from user ---> input()--> can accept any type --> result --> str

name = input("Enter the name:")
print (name)
print(type(name))
print(len(name))

#split()
#by default it will be space separated
names = input("Enter the names:").split()
print (names)
print(type(names))
print(len(names))

#split(',') --> comma separated values

names = input("Enter the names:").split(',')
print (names)
print(type(names))
print(len(names))

#Accept single integer,multiple integer values,group of integers

num1 = int(input("Enter the number:"))
print(num1)
print(type(num1))

# every builti-in datatype is a built-in function --> Functions --> objects

# usage of map() --> group of integers
numbers = list(map(int,input("Enter the values").split(',')))
print(numbers)
print(type(numbers))

numbers = list(map(float,input("Enter the values").split(',')))
print(numbers)
print(type(numbers))


#a group of float values:
temperatures = list(map(float,input("Enter the values").split(',')))
print(temperatures)
print(type(temperatures))

#Accept multiple values ---> integers
temperature,pressure =map(float,input("Enter the values").split(','))
print("temperatures is",temperature)
print("pressure is",pressure)
'''




























