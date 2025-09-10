name = input("Type your name: ")
print("welcome", name, "to this adventue")

answer = input("You are in a jungle. it has come to an and you can go (right/left). which would you like to  select ").lower()
if answer == "left":
                    answer2 = input("You came to a rive . NOw decide what do you do .(swim/back)")
                    if answer2 == "swim":
                            print("you are eaten by an aligator.")
                    elif answer2 == "back":
                            print("You loss the path")
                    else:
                            print("NO valid option")
elif answer == "right":
                    answer3 = input("You came to a rive . NOw decide what do you do .(swim/back)")
                    if answer3 == "swim":
                            print("you are eaten by an aligator.")
                    elif answer3 == "back":
                            print("You loss the path")
                    else:
                            print("NO valid option")
                
else:
        print("thanks for play")              
        
                            