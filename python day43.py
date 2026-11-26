'''
Inheritance --> single Inheritance ,Multiple Inheritance , Multilevel Inheritance

#Banking Scenario ---> single Inheritance

# Task1: Convert same to Hierarchical also make use of public,private,
#along with classmethods,class variables usage
# Task1: Convert same to Hierarchical also make use of public,private,
#along with classmethods,class variables usage

#kid-Father property Scenario --> constructor overriding,method overriding.
class Father:
    """Father Property only interms in cash"""
    def __init__(self):
        self.property = 5000000
    def father_prop(self):
        print(f' Father Property is{self.property}')
#class Kid(Father):
    #pass
class Kid(Father):
    """Kid has started earning"""
    def __init__(self):
        self.property = 250000
    def Kid_prop(self):
        print(f'Kid property is {self.property}')
        print(f'Total property is {self.property + self.property}')
#obj = Father()
#obj.father_prop()
obj = Kid()
print(obj.property)
obj.father_prop()
obj.Kid_prop()
'''
#in above we have seen constructor overriding,as we defined constructors in below
#base class and derived class()?

#constructor overriding can be avoided by usage of super()
'''
calling superclass constructor --->super().__init__()
calling superclass constructor with args --> super().__init__(args)
calling superclass method ---> super().method()


class Father:
    """Father Property only interms in cash"""
    def __init__(self):
        self.fproperty = 5000000
    def father_prop(self):
        print(f' Father Property is{self.fproperty}')
#class Kid(Father):
    #pass
class Kid(Father):
    """Kid has started earning"""
    def __init__(self):
        super().__init__()#calling superclass constructor
        self.kproperty = 250000
    def Kid_prop(self):
        print(f'Kid property is {self.kproperty}')
        print(f'Total property is {self.kproperty + self.fproperty}')
obj = Kid()
obj.father_prop()
obj.Kid_prop()

#calling superclass constructor with arguments

class Father:
    """Father Property only interms in cash"""
    def __init__(self,prop1):
        self.fproperty = prop1
    def father_prop(self):
        print(f' Father Property is{self.fproperty}')
class Kid(Father):
    """Kid has started earning"""
    def __init__(self,prop2,prop1):
        super().__init__(prop1)#calling superclass constructor with args
        self.kproperty = prop2
    def Kid_prop(self):
        print(f'Kid property is {self.kproperty}')
        print(f'Total property is {self.kproperty + self.fproperty}')
obj = Kid(450000,2500000)
obj.father_prop()
obj.Kid_prop()

#Method overriding ----->when we define same method same in parent class and
#also in child class,it will result in method overriding,to get rid of this
#we prefer ---> super().method()

class Square:
    """Base class"""
    def __init__(self,X):
        self.X = X
    def area(self):
        return self.X**2
class Rectangle(Square):
    """Derived class with constructor and method name same"""
    def __init__(self,y,x):
        super().__init__(x)
        self.y = y
    def area(self):
        return f'Area of Rectangle is {self.x * self.y}'
a1 = Rectangle(8,7)
print(a1.rarea())
print(a1.sarea())
#this is accepteble when we have different method names

class Square:
    """Base class"""
    def __init__(self,x):
        self.x = x
    def area(self):
        print(f'Area of dquare is {self.X**2}')
class Rectangle(Square):
    """Derived class with constructor and method name same"""
    def __init__(self,y,x):
        super().__init__(x)#calling superclass constructor with args
        self.y = y
    def area(self):
        super().area()#calling superclass method
        print(f'Area of Rectangle is {self.x * self.y}')
x,y = map(int,input("Enter the values").split(','))
Obj1= Rectangle(y,x)
Obj1.area()
'''
#(TASK 2AND TASK1)


















































































