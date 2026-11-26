'''
day 28/09/26

input() --> Input Formatting

print() --> Output Formatting (fstring)
'''

a,b = 13,4.5
'''print(a,b) #by default sep =' '
print(a,b,sep=',')
print(9,15,sep=':')
print('codegnan','python','vizag',sep='---->')
#end by default throws new line,we can modify it...
print(a,b,end=' ')
print("codegnan is in vizag",end='\t')
print("PFS6 AND DA6")
print()
print('---------->Wlcome to the Game-------->')


#Use print() and build a simple calculator application
#ask inputs from user --> add,subtract,multiply and divide

a = int(input("Enter a number:"))
b = int(input("Enter a number:"))
print(a+b)
print(c-d)
print(e*f)
print(g/h)


#Usage of %d,%f,%s --> prefer this type only when ur working on calculations
#print("Usage of %"%(args))
price = 45.356;grade = 'A';stock = 15
#print("%d"%price)
#print("%d"%grade) #TypeError
#print("Price is %d"%price)
print("Price is %f"%price)
print("Price is %.f"%price) #gives as %d value
print("Price is %.1f"%price)
print("price is %s"%grade)

#Area of circle when radius is 3.5 cm,round off the area to 2 decimal values
#take pi value as 3.1416

radius = 3.5
pi = 3.1416
area = pi*(radius**2)
print("Area of Circle is %.2f"%area)

#New Style Formatting --> fstring (most recommended after Python 3.9 version
name = "Codegnan";batch="DA6"
print(f'{batch} is in {name}')
print(f'Samitha is in {name}')

'''
#Control Block Statements -->They control the flow of the program
#Conditional Statements (if,elif,else)
#Repition Statements (Loops) (for,while)
#Jumping Statements (break,continue,pass)

'''
Syntax for conditional statements:

if <condition>:
   statement(s)...
   .........
   .....
elif <condition>:
     statement(s)...
     ..........
else:
     statement(s)...
     .......
'''
#BMI Converter (Body Mass Index -->weight,height) (weight kgs,height cms,meters)
#height --> feets ->1 feet --> 12 inches --> 1 inch --> 2.54 cm
#1 feet --> 30.48 cm --> 0.3 m
#bmi = weight / ((height)**2)

weight = int(input("Enter the weight in kgs:"))
height = float(input("Enter the height in meters:"))
name = input("Enter the name")
bmi = weight / ((height)**2)
print(bmi)
#print(bmi)
#now lets divide into categories
'''
<18.5 --> Underweight
>=18.5 - 24.9 --> Healthy
>=25 - 29.9 --> Overweight
>30 --> Obesity
'''
weight = int(input("Enter the weight in kgs:"))
height = float(input("Enter the height in metres:"))
name = input("Enter the name")
bmi = weight / ((height)**2)
if weight > 0 and height > 0:
    bmi = weight / ((height)**2)
    if bmi<18.5:
        print(f'BMI of {name} is {bmi} and you are Underweight --> Eat well')
    elif bmi>=18.5 and bmi <=24.9:
        print(f'BMI of {name} is {bmi} and you are Healthy --> Keep consistent')
    elif bmi >=25 and bmi <=29.9:
        print(f'BMI of {name} is {bmi} and you are Overweight -->\
          Start Exercising')
    elif bmi>30:
        print(f'{name} is in Obese Category and bmi is {bmi}')
else:
    print("Do enter only +ve values greater than 0")

#Task --> User can enter height in centimeters,feets --> metres
#cal BMI
#make all user validations for height --> cms,feets
#Github links    






















































