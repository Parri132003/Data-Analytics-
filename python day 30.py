'''
Day 30 18/09/26

BMI Scenario --> link with Exception handling with usage of while

while <condition>:
    statement(s)...
    ----------------
-->    # task --> for same below scenario accept 10 users input and store
#the data in dictionary
by usiny any of this in a program (whlie,for) in same  scenario



while True:
    #Now we are gonna link BMI case to it with exception handling
    try:
        weight = int(input("enter the weight in kgs:"))
        height = float(input("enter the height in metres:"))
        if weight > 0 and height > 0:
            #print(weight, height)
            #break#terminate the loop
            continue # it skips the current execution and proceed for next
        else:
            print (" value must be positive")
    except Exception as e: # ValueError
        print(e)
bmi = (weight) / ((height)**2)
if bmi<18.5:
     print(f'BMI  is {bmi} and you are Underweight --> Eat well')
elif bmi>=18.5 and bmi <=24.9:
     print(f'BMI  is {bmi} and you are Healthy --> Keep consistent')
elif bmi >=25 and bmi <=29.9:
     print(f'BMI is {bmi} and you are Overweight -->\
          Start Exercising')
elif bmi>30:
     print(f'you are in Obese Category and bmi is {bmi}')

print("\n------ User Details -------")

for name, data in users.items():
    print("Name:", name)
    print("Weight:", data["weight"])
    print("Height:", data["height"])
    print("BMI:", round(data["bmi"], 2))
    print("Category:", data["category"])
    print("---------")

# file handling --> create files, make some changes over file
#we will use open(),with() -->.text files
# we have diffrent modes --> 'r','w','a','r+'

#first we will create a .txt file and write some content to it--->'r'


file = open('python project.txt','r')
#print(file)
#now to read content from the file
#print(file.read())
#print(file.readline()) # reads a single line from the file
print(file.readlines()) #return list of lines


#'w' mode --> it automatically creates a new line and if same file is existing
#it overrides
file = open('madhu,txt','w')
print(file)
#print(file.read()) #it is not readable
file.write("PFS6and DA6 students are too good")
file.close()# once the file is closed then only the data is written to file

#we can use with keyword
with open('madhu,txt','w')as file:
     #print(file) #in this case we already madhu.txt file the content is override
     file .write("PFS6and DA6 students are gradually improving")
     file.write("yes they are good but sometimes mischevious")
     file.write("\nBut they follow what we aaasay")
     #no need for usage of close() content will be directly written

data = ["codegnan","madhu","vizag","DA"]
data.append('\nAgenticAI')
with open ("qw.txt",'w')as file:
    #file.write(data) in this case write() fails as it needs only str
    for text in data:
        file.write(text)
with open('asdf.txt','w')as file:
    file.writelines(data)# this can directly insert the data from the list

#'a'----> will create a new file,if file is already existing content will
#be added instead of overriding
with open('asdf.txt','a')as f:
    f.write("\n Today we are having a webinar related to voiceAI Agent")
'''  
#'r+' ---> perform both read and write operations
with open ('asdf.txt','r+')as f:
    #print(f.read())
    f.write("\n Webinar is very important")# in this case it starts writing
    #when we use write()first and then read()
    print(f.read())


    













