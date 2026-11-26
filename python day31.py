'''
for <temp> in range(obj):
     statement(s)...

     
Nested loop: ---> (for in for)
These are primarily used for pattern printing
Matrix operations and problems solving scenarios(data structures)....

syntax:

for i in range(outer_loop_range):
    for j in range(inner_loop_range): #inner loop will be completely executed
                                      # for every outer loop
        #code block


for i in range(3): #i-->0,1,2
    for j in range(2):#j --->0,1
        print(f'i= {i},j ={j}')

#in above case for complete j value of 0 i value will be 0,1,2 and follows
#same for others

for i in range(3): # in this case both i and j are same
    for j in range(3):
        print(i,j)

for i in range(3):
    for j in range(3):
        print(i,j,end=' ')#now entire result will be in one single line
        print("python")
    #print('codegnan')
    print()#only when inner loop is complete before starting outer
           #loop it generates 

for i in range(2):#i -> 0,1
    for j in range(i):#first i value will be 0 loop doesn't start for j
        print(f'i={i},j={j}')
     
for i in range(3):
    for j in range(i+1):
        print(f'i={i},j={j}')

for i in range(3):
    for j in range(i-1):# as here for i=0,j becomes -ve,i =1 j becomes 0
        print(f'i={i},j={j}')

#now lets link above to patterns
#square pattern

for i in range(3):
    for j in range(3):
        print('*',end=' ')
    print()
# Rectangle pattern
#same as square pattern we just change inner loop
for i in range(3):
    for j in range(4):
        print('*',end=' ')
    print()
* * * * 
* * * * 
* * * *

# Number based patterns --> Row wised,column wised...
for i in range(3):#i -->0,1,2
    for j in range(4): #j-->0,1,2,3
        print(j+1,end=' ')
    print()
1 2 3 4 
1 2 3 4 
1 2 3 4 

#now keeping both start and end values
for i in range(1,5):
    for j in range(1,5):
        print(i,end=' ')
    print()
1 1 1 1 
2 2 2 2 
3 3 3 3 
4 4 4 4 

#outer loop determines number of rows
#inner loop determines number of columns

#for above number grid lets take square pattern as example
num = 1
for i in range(3):
    for j in range(3):
        print(num,end=' ')#check here by changing end argment
        num+=1
    print()

A A A A
B B B B
C C C C
D D D D

 

















