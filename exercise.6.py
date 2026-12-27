import  random

beats = {'s': 'w', 'w': 'g', 'g': 's'}

while True:
    player= input("Enter your choice (s for snake , w for water , g for gun and q for quit): ").lower()
    compguss= random.choice(['s','w','g'])
    

    if player not in ['s','w','g','q']:
       print("Invalid input. Please enter 's', 'w', 'g' or 'q' to quit: ")
       continue
    elif player == "q":
        break
    print("Computer chose:", compguss)
    if player == compguss:
        print("It's a Draw")
    elif beats[player] == compguss:
        print("you win")
    else:
        print("you lose")
        
