print('welcome to my computer quize  game project-1 ')



playing = input('Do you want to play? ')

if playing.lower() != "yes":
                    quit()
print("Okay! lets play :")
score = 0

answer = input("1. What is the capital of Bangladesh? ")
if answer.lower() == "dhaka":
        print('1-correct! ')
        score += 1
else:
        print("1 - loss")


answer = input("2. What is the capital of India? ")
if answer.lower() == "dellih":
        print('2-correct! ')
        score += 1
else:
        print("2 - loss")




answer = input("3. What is the capital of America? ")
if answer.lower() == "wasington":
        print('3-correct! ')
        score += 1
else:
        print("3 - loss")




answer = input("4. What is the capital of Vutan? ")
if answer.lower() == "kuetnam":
        print('4-correct! ')
        score += 1
else:
        print("4 - loss")




answer = input("5. What is the capital of England? ")
if answer.lower() == "london":
        print('5-correct! ')
        score += 1
else:
        print("5 - loss")


print("you got "+ str(score) + " answer correct! out of 5")
print("you got " + str((score/5) *100)+"%.")