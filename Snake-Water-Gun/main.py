import random
'''

0 - Gun
1- water 
-1 - snake

'''

computer= random.choice([-1,0,1])
you=(input("Enter your choice : "))
dict={"s": -1 , "w" : 1 , "g": 0}
revdict={-1: "snake", 1:"water", 0:"gun"}

user=dict[you]
print(f"you chose {revdict[user]} \ncomputer chose {revdict[computer]}")

if(computer == user):
    print("its a Draw")

        

else : 
    if(computer == -1 and user == 0 ):
        print("you won !!!")
    elif(computer == -1 and user == 1):
        print("you lose  !!!")
    elif(computer==1 and user == 0 ):
        print("you lose !!!")
    elif(computer==1 and user == -1):
        print("you won !!!")
    elif(computer==0 and user == 1 ):
        print("you won  !!!")
    elif(computer ==0 and user == -1 ):
        print("you lose !!!")
    