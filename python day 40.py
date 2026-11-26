'''
OOP ---> Object Oriented Programming ---> it is a principal or paradigm
which revolves around objects.
to work with objects not only with functions

It has two main concepts
---> Attributes (data)--> characteristics of an object
---> Methods (behaviour) ---> it perform the actions for the object

An object is a real world entity,whereas class is a blueprint of an object.

chair --->Object
Tools,wood  -->Memory                                       #class-->powerhouse
Dimensions (blue prient) class                               #function-->house
carpenter ---> user

syntax ---> class is the keyword

class ClassName:
    """Doc string"""                    class ClassName:
    #Attributes (characteristics)       """Doc string"""
    ............                        def__int__(self,attrs):
    ............                 (or)   ........................
                                         .......................
    #Methods(behaviour)
    def method(self)                          def method(self):
        ......                                statements(s)....
        statement(s)..                        ..................
        ........
        
a = ClassName()
b  = ClasName()

#OOP --->Encapsulation,Inhertiance,Polymorphism,Abstraction
#Encapsulation --> It is one of the key proprrties of OOP,which bundles
#the data including attributes and methods into single class.
#It provides accessibility (public,private,protected)
#students Class with basic details

class Students:
    """students class with basic details"""
    #Attributes
    name = "Akash"
    age =  18
    location = "vizag"

    #Behaviour(Actions)
    def details(self):
        print(f'{self.name} is {self.age} years old and is {self.location}')
s1 = Students()
print(dir(s1))
print(s1.age,s1.name,s1.location)
s1.details()
print(s1.__Class__)#returns classs name(__class__) --> dunder class
print(s1.__doc__)#returns doc string
print(s1.__dict__) #returns empty as we didnot have constructor (method)
#whatever objects we create its only same
s2 = Students()
s2.name = "saketh"
s2.details()
s2.age = 32
s2.location = "Hyderabad"
s2.details()

#in above case we want to modify the attributes such that we can create
#multiple objects with specific attributed and methods
class Students:
    """Students Class with Actions"""
    def profile(self,name,age,email_id,mobile):
        self.name = name
        self.age = age
        self.email = email_id
        self.phone = mobile
    #To display the details
    def display(self):
        print(f'Students name is {self.name}')
        print(f'student email id is {self.email} and age is {self.age}')
s1 = Students()
s1.profile("Akash",18,"akash123@gmail.com",9876543210)
s1.display()
print(s1.__dict__)
s2 = Students()
s2.profile("madhu",23,"madhuparri25@gmail.com",9391456837)
s2.display()

#now we will  same take above example and create constructor
class Students:
    """Students Class with Actions"""
    def profile(self,name,age,email_id,mobile):
        self.name = name
        self.age = age
        self.email = email_id
        self.phone = mobile
    #To display the details
    def display(self):
        print(f'Students name is {self.name}')
        print(f'student email id is {self.email} and age is {self.age}')
s1 = Students ("Yashu",24,"yashaswi1230@gmail.com",1987654321)
s1.display()
print(s1.__dict__)
s2 = Students("Sam",21,"sam123@gmail.com",987654322)
s2.display()
print(s2.__dict__)
'''
#TASK  --> create a cars class with attributes as brand,colour,price
class Cars:
    """Cars Class with Actions"""

    def profile(self, brand, colour, price):
        self.brand = brand
        self.colour = colour
        self.price = price

    # To display the details
    def display(self):
        print(f'Car brand is {self.brand}')
        print(f'Car colour is {self.colour}')
        print(f'Car price is {self.price}')


c1 = Cars()
c1.profile("Toyota", "blue", 1500000)
c1.display()
print(c1.__dict__)

c2 = Cars()
c2.profile("Honda", "red", 1200000)
c2.display()
print(c2.__dict__)































































































0




















