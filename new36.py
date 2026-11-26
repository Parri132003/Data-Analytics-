'''
a module is a python file (.py) containing usable logic

import pythonday36
#print(dir(pythonday36))#dir will return all available methods
#print(type(pythonday36.data))
#print(type(pythonday36.details))

#always first check the type

print(pythonday36.data)
print(pythonday36.details("codegnan","vizag"))

#in above cases we are accessing via module name

#from keyword heps you to get reqd methods/attributes
from pythonday36 import data
print(data)
print(data.keys())

data['marks'] = [45,35,25,20]
print(data)

#print(details())it raises error as its not imported
print(pythonday36.__doc__)#it returns doc string (description)
'''
#we can use also * to get all meyhods/attributes
from pythonday36 import*
print(data)
print(details('asha','hyd'))




