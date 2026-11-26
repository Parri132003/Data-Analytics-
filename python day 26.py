'''
day 26(12/09/26)

batch = ['sai','PFS-6','DA-6','Saketh','akash','python','anil']

#print(batch[2:6:3])#first 2:6 -->skip  2 elements
#print(batch[1:7:-2]) #in this case u will receive empty list
#print(batch[-1:-4:-1]) # in this case we come in reverse order
#print (batch([-1: -4:-2])
# in above cases be careful while applying negative step count

#lets include tuple in above list(tuple are Immutable)
batch.insert(2,("vizag","hyd","vijayawada"))
print (batch)
#print(len(batch))
#as we have a tuple inside  a list
print(len(batch[2]))
print (batch[2][:2])#("vizag","hyd")
print(batch[2][1])# this returns 'hyd'---->string
print(batch[2][::2])# return ("vizag","vijayawada")
print(batch[2].index('hyd'))# tuple will have only count,index
#index ---> first occurance
#count-----> returns the count of objects
print(batch[2].count('codegnan'))# returns count as 0
#index will return  as error, where as count will return as 0
print(len(batch[2]))
print (batch[2][:2])#("vizag","hyd")
print(batch[2][1])# this returns 'hyd'---->string
print(batch[2][::2])# return ("vizag","vijayawada")
print(batch[2].index('hyd'))# tuple will have only count,index
#index ---> first occurance
#count-----> returns the count of objects
print(batch[2].count('codegnan'))# returns count as 0
#index will return  as error, where as count will return as 0

batch.insert(3,['pfs','da','jfs'])
print (batch)
# now let us apply some of list functions in above batch list
print(batch[3])
print(batch[3][1])
#to convert only jfs as upper case --->jfs
batch[3][2] = batch[3][2].upper()
print(batch[3][2])
# now we wanted to add new course in batch[3] position -->AAA
batch[3].append('AAA')
print(batch[3])
print(len(batch))

print (batch)
batch.remove('akash')
print(batch)
#remove ---> value,pop ----->index
batch.pop()#pop by default removes last index value
print(batch)
#batch[2].remove('hyd')#raises Attribute Error
#del batch [2][1] # tuple is immutable so we  cant insert/remove
# we want to remove entire data but keep the list as it is ---> clear()
batch.clear()
print(batch)
'''
# lets work on DICTIONARIES
#dict---> {k:v},keys must be unique
#keys can be int,float,string,list

details = {}
print(len(details))
details['batch'] = ['PFS6']
print(details)
details['course'] = ['python']
print(len(details))
print(details)
details['students'] = ['Sai','Hema']
#we want to update then dictionary
details.update({'branch':( 'hyd','vizag'),
                'subjects':{'python','aptitude','softskills'}})
#print(details)
#print(len(details))
#keys(),values(),items()
#print(details.keys()) #returns only keys
#print(details['batch'])
details['batch'].extend(['JFS','DA'])
print(details)
details['students'].extend(['Anil','sana','akash'])
print (details) #here key should be checked
details['subjects'].add('DSA')# set is unique and unordered
print(details)

























