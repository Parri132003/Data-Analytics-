'''
Now along with subject we will also add attachment
'''
import email
import smtplib
#MIME --> Multipurpose mail extension
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
#now to add attachment
from email.mime.base import MIMEBase #to addup our attachment
from email import encoders
#now add from,to,subject
From = "samipotnuru@gmail.com"
To = "sharondarla2702@gmail.com"
subject = "Email Automation Project using Python"
msg['From'] = From
msg['To'] = To
msg['Subject'] = subject
body = "Hii ra...Lilliput"
#we will be using MIMEBase and Encoders to use the attachement
msg.attach(MIMEText(body))
part = MIMEBase('application','octet-stream')
part.set_payload(open(attach),'rb').read()
#now we will use encoders to encode the file
encoders.encode_base64(part)
#now to add the header the file
part.add_header('content-Disposition',
                'attachement ;filename="%s" '%(os.path.basename(attach)))
msg.attach(part)
text = msg.as_string
server = smtplib.STMP('smtp.gmail.com',587)
server.starttls()
server.login(From,"lfhw hqqk vmls fyzd")
server.sendmail(From,To,text)
server.quit()
print("Mail sent")

#you can link this to virtualAssistant and send mail to frds



