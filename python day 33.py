
'''
variable length arguments (*args),keyword variable length arguments(**kwargs)

variable length arguments : we can pass any number of  arguments ,but that data will be
stored in a ________,butbut we use symbolically *args as representation.

def new(*a):
    """usage of variable length arguments"""
    print(a)
    print (type(a))
#new () # it returns empty tuple as we did not pass any args
#new(1,2,3)
#new(12,3)
#new("codegnan","saketh","python",34)

details = [1234,'Data','webinar','Hackathon']
new(details)# in this case entire list is stored inside a tuple as a single
#obj
new(details)# in this case extractthe values from the above list as
#a tuple

a,b,c =1,3,4
#in the below case we can pass any niumber of values into a object
#using *representation
a,*b,c = 1,"saketh" ,"data","codegnan",34
print(a)
print(b)
print(c)

#*is mainly used to unpack the values from collection
a = ['codegnan','python','data',24,6.7]
print(*a)
for i in a:
    print(i,end=' ')
#in above case both for loop and line 32 result is same

#Task: find the sum of arguments in a function

def add (*a):
    """Sum of arguments usage using *args"""
    print(a)
    print(type(a))
    #we need to have output variable
    result = 0
    for i in a:
        #if type(i)==int or type(i)== float:
         if type(i) in (int,float):
           result = result +i
        #print(result)
    return result
#print(add())
#print(add(1,3,4))
print(add(12,3,4,'codegnan','saketh',2.3))

Keyword Variable length arguments -->  we can pass ny number of keyword
arguments,we will use the representation as  **kwargs,data is stored in dictionary...

def admission(**kwargs):
    """usage of keyword variable length arguments"""
    print(kwargs)
    print(type(kwargs))
admission() #empty dictionary
admission(name="saketh",mobile=98076564231,email_id='saketh@gmail.com')

details ={'idno':[234,345,324],
          'name':['Akash','Dileep','sunny'],
          'batches':['DA','PFS','JSF']}
admission(**details)
'''
#usage of both *args and **kwargs into a function

def simple(*a,**b):
    """usage of *args and **kwargs"""
    print(a)
    print(b)
    result = 0
    for i in a:
        #if type(i) == int or type(i) == float:
        if type(i) in (int,float):
            result = result +i
    print(result)
    for key,value in b.items():
        print(f'key is{key}')
        print(f'value is{value}')
simple()
simple(1,2,3,'poll',23,name="codegnan",place="vizag")
#simple(23,4,batch="pfs6",data="python",3.5)#positional arguments always
#follow keyword arguments






























