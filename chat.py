# Rule base python chat bot 
import datetime 
import time 

name = input("Enter your name : ")
presentHours = datetime.datetime.now().hour

if 6 <= presentHours <= 12:
    print("Good morning",name)
elif 12 <= presentHours <= 17:
    print("Good afternoon",name)
elif 17 <= presentHours <= 20:
    print("Good evening ",name)
else :
    print("Good night ",name)
    
print("welcome to rule base based Chatbot")
print("You can ask me basic question , Type 'bye' to exit from the bot")

# Chatbot Memory Creation [ dictionary of responses ]

resposes = {
    "hello":"Hi, welcome. How can I help you ? ",
    "how are you":"I am fine , thank you for asking ",
    "who are you":"I am smart AI chatbot ",
    "motivate me": "Keep going you are doing great work trust your process ",
    "happy":"Great to hear that ",
    "functions":"line of code "
}

# Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in resposes:
        if eachKey in userQuestion:
            return resposes[eachKey]
    return "I don't know what you asking to me "


# Take user input 
while True:
    userInput = input("Ask your question: ")
    reply = getResponseOfBot(userInput)
    print("Bot response : ",reply)

    if "bye" in userInput.lower():
        break