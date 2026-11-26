'''
Polymorphism ---> Method Overriding, method overriding (super(),
operator overloading (usage of magic methods)

a='5'
b='6'
#if a and b are integers --> addition,a and b are strings -->concat
#tenaton,if a and b are lists --> merging
print(a+b)
print(6+7)
print([6,7]+[9,4])
#if u consider integers
a = 7;b = 8
print(a.__add__(b))
a=[1,2,4]
print(a.__add__([1,2,4])) a + [2,3,4]
print(a.__len__()) #len(a)
print(a.__delitem__(2)) #del a[2]
print(a)

#now let us understand how above dunder methods such as __add__
#__str__

class WatchHistory:
    """We want to calculate the WatchHistory of user"""
    def __init__(self,hours):
        self.hours = hours
    #here if we want to calculate the WatchHistory
#a =WatchHistory(120)
a = WatchHistory(120)
b = WatchHistory(40)
#print(a+b)
print(a.hours + b.hours) #here directly we have taken integers

class WatchHistory:
    """We want to calculate the WatchHistory of user"""
    def __init__(self,hours):
        self.hours = hours
    #here if we want to calculate the WatchHistory
    def __add__(self,value):
        return self.hours + value.hours
#a =WatchHistory(120)
a = WatchHistory(120)
b = WatchHistory(40)
print(a+b)
#So in case we are overloading our dunder add method

class WatchHistory:
    """We want to calculate the WatchHistory of user"""
    def __init__(self,hours):
        self.hours = hours
    #here if we want to calculate the WatchHistory
    def __add__(self,value):
        return self.hours + value.hours
    def __str__(self):
        return f"The WatchHistory is {self.hours}"
a = WatchHistory(30)
b = WatchHistory(40)
print(a)
print(a+b)
'''

#Abstraction : It is one of the key feature of OOP which helps in
#implementing important information, if we want to invoke a specific
#method from a base class to be applied for all derived classes
#abc module
import abc
from abc import ABC,abstractmethod
#Instagram ---> upload photo,upload video,upload reel
class Content(ABC):
    @abstractmethod
    def upload(self):
        pass
class Photo(Content):
    def upload(self):
        print(f'Photo is Uploading')
        print(f'Compressing Photo')
        print(f'Uploaded Photo with Effects')
class Video(Content):
    def upload(self):
        print(f'Video is uploaded')
        print(f'Encoding the Video')
        print(f'Video is compressed without loosing quality')
class Reel(Content):
    def upload(self):
        print(f'Adding Effects to the Reel')
        print(f'Uploading the reeel')
        print(f'Reel is uploaded with tags')
contents = [Photo(),Video(),Reel()]
for content in contents:
    content.upload()














































































































































