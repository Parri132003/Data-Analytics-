'''
OOP ---> Encapsulation --> it is one of the key features of oop, it binds(bundles)the
the data (attributes) and methods (actions) around a single class.
it also provides specific accessibility as public, proctected and private Attributes

let's understand in details about each one in detail

public Attributes ---> These are defined inside the class and can be modified
outside the class

class users:
    """users data"""
    def __init__(self,name):
        self.name = name #public attribute
    def details(self):
        print(f'User name is {self.name}')

u1 = users("madhu")
u1.details()
print(u1.name)
u1.name = "samitha" #modifying public attribute
u1.details()

#Proctected Attribute : this is generally preferred in developer point of view
#as a hint,we generally use single underscore before the attribute, they can
#also be modified outside the class
class Users:
    """Users data"""
    def __init__(self,name,_otp):
        self.name = name #public attribute
        self._otp = _otp#protected attribute
    def details(self):
        print(f'User name is {self.name}')
u1 = Users("madhu",8745)
print(u1._otp)
u1._otp = 3425
print(u1._otp)

#private Attribute ----> in this casev we make the attribute name with double
#leading underscores, in very specific where the attribute need not be accessed
#directly such as we make it as __var
#python breaches it by Name Mangling,but we prefer usage of setters and Getters
#Accessors/Madifiers
class Users:
    """Users data"""
    def __init__(self,name,_otp,__password):
        self.name = name #public attribute
        self._otp = _otp#protected attribute
        self.__password = __password#private attribute
    def details(self):
        print(f'User name is {self.name}')
u1 = Users("madhu",1234,"madhu098")
print(u1.name)
print(u1._otp)
#print(u1.__password)#it raises Attribute Error as we made it private
print(u1._Users__password)#here NameMangling is used as we can access
#private attribute by classname with leading underscore usage....

#As NameMangling is not recommended approach we make  use of Accessors and
#modifiers in python

class Users:
    """Users data"""
    def __init__(self,name,_otp,__password):
        self.name = name #public attribute
        self._otp = _otp#protected attribute
        self.__password = __password#private attribute
    #To make userb of pravite attributes (getter method)
    def get_password(self):
        #return"*****"
        return self.__password
    #now to modify the password (setter method)
    def set_password(self,new_password):
        if len(new_password) >=6:
            self.__password = new_password
            print("password is Updated")
        else:
            print("Makes sure to have password with min 6 characters")
    def details(self):
        print(f'User name is {self.name}')

u1 = Users("madhu",6677,"admin")
print(u1.get_password())
u1.set_password("admin2")#now password is update for u1 user
print(u1.get_password())
print(u1.__dict__)
u2 = Users("sweety",9988,"asdfgh")
print(u2.get_password())
u2.set_password("qwer")
print(u2.get_password())
print(u2.__dict__)

#so we prefer usage of Accessors and Modifiers in case of private attributes
#to acces and modify the data ,we can also use it for protected Attributes.

#Task : User getter and setter methods for both  proctected and private
#attributes (task a new scenario), additionally u can also have
#punlic attribute

#Inheritance ---->Single Inheritance,Multiple  Inheritance,Multilevel Inheritance
#Hierarchical Inheritance, Hybrid Inheritance

#Inheritance --> it is one of the key features of oop, which helps in
#acquiring or reusing the properties(attributes,methods) from one class
#to another class

class Base_class:#parent class
    statement(s)...
    .............
class Derived_class(Base_class): #Derived --> child class
    statement(s)...
    ...............

#single Inheritance --->fingerprints

Class A:
    statement(s)..
    ............
Class B(A):
    statement(s)..
    .............

#let's take example of social media login
class Users:
    """User details"""
    def __int__(self,fname,lname):
        self.fname = fname
        self.lname = lname
        #initial case we just display
        def full_name(self):
            return self.fname +self.lname
#u1 = Users("madhu","parri")
#print(u1.full_name())
class User_v1(Users):
    pass
u1 = User_v1("madhu","parri")
print(u1.full_name())

class User_v1(Users):
    pass #this is like placeholder (only for syntax)
class User_v2(Users):
    """updating username"""
    def update_name(self):
        return self.fname.tittle().strip()+" "+self.lname.tittle().strip()
u1 = User_v2("madhu","  parri")
print(u1.full_name())
print(u1.update_name())

#using single inheritance we will make user of class attributes and classmeting
#along with the importance of super() (constructor overriding/method overriding)

'''
class BankAccount:

    def __init__(self, name, account_no, balance, pin):
        # Public attribute
        self.name = name

        # Protected attribute
        self._account_no = account_no

        # Private attributes
        self.__balance = balance
        self.__pin = pin

    # Getter for protected attribute
    def get_account_no(self):
        return self._account_no

    # Setter for protected attribute
    def set_account_no(self, account_no):
        self._account_no = account_no

    # Getter for private balance
    def get_balance(self):
        return self.__balance

    # Setter for private balance
    def set_balance(self, balance):
        self.__balance = balance

    # Getter for private PIN
    def get_pin(self):
        return self.__pin

    # Setter for private PIN
    def set_pin(self, pin):
        self.__pin = pin


# Creating object
b1 = BankAccount("Madhu", "ACC101", 25000, 1234)

# Public attribute
print("Name:", b1.name)

# Protected attribute using getter
print("Account Number:", b1.get_account_no())

# Private attributes using getters
print("Balance:", b1.get_balance())
print("PIN:", b1.get_pin())

# Modifying values using setters
b1.set_account_no("ACC202")
b1.set_balance(30000)
b1.set_pin(5678)

print("\nAfter Modification:")
print("Account Number:", b1.get_account_no())
print("Balance:", b1.get_balance())
print("PIN:", b1.get_pin())






























































