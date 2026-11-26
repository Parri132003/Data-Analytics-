'''
pay a game ---> Rock paper scissors --> random
create a QR code
#pay a game3 -> Rock paper scissors
import random
player1 =input("Enter any one of the below:Roack,Paper,Scissors").lower()
player2 = random.choice(['Rock','Paper','scissors']).Lower()
print(player2)
if player1 =="rock" and player2 == "paper":
   print("player2 won")
elif player1 =="paper" and player2 == "scissors":
    printy("player2 won")
elif player1 =="scissors" and player == "rock":
    print("player2 won")
elif player1 == player2:
    print("Its a Tie")
else:
    print ("player1 won")
'''
#you should include above game  in virtual assistant either as a module or
    #function ---> it should play game

#QRcode creation -> pip install pyQRcode
import pyqrcode
import png
link ="https://www.linkedin.com/in/madhu-latha-parri-42281435b"
#now we will create qrcode for above link
qr = pyqrcode.create(link)
#print(qr)
#now we need to create image  for our qrcode
#pip install pypng
qr.png("myqr.png",scale =10)#scale defines the size of the image

#your task is make your virtual assistant
#play RPS game
#play number game
#play yur fav video song
#create a qrcode
#open your desired file in your system
