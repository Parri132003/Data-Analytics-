'''

30/09/26

Email Automation using Python -->First we need to turn on 2-step Verification
Create App Password

smtplib --> Simple Mail Transfer Protocol


import smtplib
#First we need to connect to Gmail Server
server = smtplib.SMTP('smtp.gmail.com',587)
print(server)
#starting the connection
server.starttls()
server.login('madhuparri25@gmail.com','lfhw hqqk vmls fyzd')
message = "Hello ra...good morning, have a nice day!!"
server.sendmail("madhuparri25@gmail.com",
                "samipotnuru@gmail.com",message)
server.quit()
print("Mail Sent...")

#Now we will add subject and proper to address to the mail using email

import email
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
msg = MIMEMultipart()
print(msg)
#now add from,to,subject
From ="madhuparri25@gmail.com"
To = "samipotnuru@gmail.com"
subject = "Email Automation Project using Python"
msg['From'] = From
msg['To'] = To
msg['Subject'] = subject
body ="Prepare well and make sure to present well"
msg.attach(MIMEText(body))
#finally we will convert above as string
text = msg.as_string()
server = smtplib.SMTP('smtp.gmail.com',587)
#starting the connection
server.starttls()
server.login('madhuparri25@gmail.com','lfhw hqqk vmls fyzd')
server.sendmail(From,To,text)
server.quit()
print("Mail Sent")
'''
#Now to extend this we can also send random OTP to users

import email
import smtplib
# MIME --> Multipurpose mail extension
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import math, random
msg = MIMEMultipart()
#as we want to generate random number
digits = "0123456789"
OTP = "" #user creation 
#now we will create OTP using math and random
for i in range(4):
    OTP += digits[math.floor(random.random()*10)]
#print(OTP)
body = f'Your OTP is {OTP}'
From ="madhuparri25@gmail.com"
To = "samipotnuru@gmail.com"
subject = "you have received an order"
msg = MIMEMultipart()
msg['From'] = From
msg['To'] = To
msg['Subject'] = subject
body ="Prepare well and make sure to present well"
msg.attach(MIMEText(body))
#finally we will convert above as string
text = msg.as_string()
server = smtplib.SMTP('smtp.gmail.com',587)
#starting the connection
server.starttls()
server.login('madhuparri25@gmail.com','lfhw hqqk vmls fyzd')
server.sendmail(From,To,text)
User = input("Enter the OTP")
if user == OTP:
    print("Authorization Success")
else:
    print("Check the OTP again")





