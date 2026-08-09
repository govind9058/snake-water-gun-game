import random
computer = random.choice([1,-1,0])
you = input("enter your choice:")
youDict={"s":1, "w":-1, "g":0}
reversedict={1:"snake", 0:"gun", -1:"water" }
yourchoice = youDict[you]
print(f"computer choice : {reversedict[computer]}\nyour choice : {reversedict[yourchoice]}")
if (yourchoice== computer):
    print("draw")
else:
    
    if(computer==-1 and yourchoice ==1):
        print("you win")

    elif(computer == -1 and yourchoice == 0 ):
        print("you loss")

    elif(computer == 1 and yourchoice == -1 ):
        print("you loss")

    elif(computer == 1 and yourchoice == 0 ):
        print("you win")

    elif(computer == -0 and yourchoice == -1 ):
        print("you win")

    elif(computer == -0 and yourchoice == 1 ):
        print("you loss")

    else:
        print("something wrong")

