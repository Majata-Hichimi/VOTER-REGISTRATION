#userinput
userInput = int(input("ENTER THE AGE OF THE VOTER : "))

def voterregistration(n):
    if n >= 18:
        return "YOU CAN VOTE"
    else:
        return "YOU CAN NOT VOTE"
    
print(voterregistration(userInput))    