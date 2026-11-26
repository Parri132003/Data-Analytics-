'''
Day 29 17/09/26


#If the same above BMI Scenario we want it to be repeated for specific number
#of times

#Repetition

for temp_variable in range/collection.
    """"" statements """""
    ---------------------


#Store the name,weight and height in a dictionary/lists
#In this case we want 5 iterations to be happened

print("-------------------BMI Calculation-------------------")
for i in range(5):
    weight = int(input("Enter the weight in kgs:"))
    height = float(input("Enter the height in metres:"))
    name = input("Enter the name")
    bmi = weight / ((height)**2)
    if weight > 0 and height > 0:
        bmi = weight / ((height)**2)
        if bmi < 18.5:
            print(f'BMI of {name} is {bmi} and you are Underweight --> Eat well')
        elif bmi >= 18.5 and bmi <= 24.9:
            print(f'BMI of {name} is {bmi} and you are Healthy --> Keep consistent')
        elif bmi >= 25 and bmi <= 29.9:
            print(f'BMI of {name} is {bmi} and you are Overweight -->\
Start Exercising')
        elif bmi > 30:
            print(f'{name} is in Obese Category and bmi is {bmi}')
    else:
        print("Do enter only +ve values greater than 0")
        
-------------------------------------------------------------------------
# Store the name, weight and height in a dictionary
# In this case we want 5 iterations to be happened

print("--------BMI Calculation----------")
details = {'names':[],
           'weights':[],
           'heights':[]}
n = int(input("enter how many times you want to repeat:"))
for i in range(n):
    weight = int(input("Enter the weight in kgs:"))
    details['weights'].append(weight)
    height = float(input("Enter the height in metres:"))
    details['heights'].append(height)
    name = input("Enter the name")
    details['names'].append(name)
    bmi = weight / ((height)**2)
    if weight > 0 and height > 0:
        bmi = weight / ((height)**2)
        if bmi < 18.5:
            print(f'BMI of {name} is {bmi} and you are Underweight --> Eat well')
        elif bmi >= 18.5 and bmi <= 24.9:
            print(f'BMI of {name} is {bmi} and you are Healthy --> Keep consistent')
        elif bmi >= 25 and bmi <= 29.9:
            print(f'BMI of {name} is {bmi} and you are Overweight -->\
Start Exercising')
        elif bmi > 30:
            print(f'{name} is in Obese Category and bmi is {bmi}')
    else:
        print("Do enter only +ve values greater than 0")
print(details)


# exception handling --->
#exception handling is a mechanism to a program  which responds to run time
#errors or compilations
#exception --> it tries to make our program go in a normal flow

try,except,finally
syntax:

try:-
      #code that may cause an error...
      ......
except:-
       # code that handles the error...
       .......
finally:-
        .........
        .........

# simple scenario to understand the exception
a,b = map(int,input("enter the values").split(','))
try:
    result =a/b
    print(result)
except Exception as e:
    print("find it")
    print(e)

# same above case accept inputs in try block
try:
    a,b = map(int,input("enter the values").split(','))
    result =a/b
    print(result)
except Exception as e:
    print("find it")
    print(e)
# in above case we will get ValueError,ZeroDivisionError.....
#possible types of errors ---->TypeError,ValueError,NameError,
#TndexError,ZeroDivisionError,AttributeError,Arithmetic Error..

try:
    a,b = map(int,input("enter the value").split(','))
    result = a/b
    print(result)
except ValueError:
    print("Bossuuu sairgaa chusii enter cheyuu only integers")
except ZeroDivisionError:
    print("Make sure to give denominator greater than zero")
except NameError:
    print("please first understand the syntax and be good at spellings")
except AttributeError:
    print("please check the m,ethods/function names properly")
finally:
    print("Its done now you have understood Exception handling")

#Multiple Exceptions at a time
try:
    a=[12,3,4,5]
    print(a[0])#take one example as print(a[45])
    a.apend('codegnan')#take one example ass a.apend('codegnan')
    print(a)#take one example as print(v)
except  (IndexError,NameError,AttributeError) as e:
    print(e)
finally:
    print("Done")
'''
# practice
print("----------- Grade Checker -----------")

marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks enteredd")

elif marks >= 90:
    print("Grade: A")
    print("Remark: Outstanding!")

elif marks >= 80:
    print("Grade: B")
    print("Remark: Excellent!")

elif marks >= 70:
    print("Grade: C")
    print("Remark: Good")

elif marks >= 60:
    print("Grade:D")
    print("Remark: better, needs improvement")

elif marks >= 50:
    print("Grade: E")
    print("Remark: Poor, needs serious improvement")

else:
    print("Grade: F")
    print("Remark: Failed, needs to reappear")

    


















































        
