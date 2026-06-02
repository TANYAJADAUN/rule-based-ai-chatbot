#rule based Ai  python chatbot 

import datetime
import time


name = input("Swagat hai, enter your name: ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <=11 :
    print("Good morning,", name)
elif 11 <= presentHour <= 17:
    print("Good afternoon,", name)
elif 17 <= presentHour <=20 :
    print("Good evening, ", name)
else:
    print("Good night, ", name)


print("Namaste! Welcome to Your ChatBot ")
print("You can ask me a basic question, type 'bye' to exit from the bot")

#chatbot memory creation [ dictionary of responses]
responses = {
    "hello": "Hi, welcome. How can I help you?",
    "how are you": "I am very fine . Thank you",
    "who are you": "I am a  smart  AI chatbot ",
    "motivate me":"keep going. Every bug of your project makes you a  better developer ",
    "happy":" Great to hear that"
}

# Method/ fUNCTION TO GET RESPONSE OF CHATBOT
def getResponseofBot(userQuestion):
       userQuestion = userQuestion.lower()
       for eachkey in responses:
        if eachkey in userQuestion:
         return responses[eachkey]
              
         return "I am not able to tell that yet..."
# take user input 
while True:
    userInput = input("Please ask your question:")
    reply =  getResponseofBot(userInput)
    print("Bot response :", reply)

    if "bye" in userInput.lower():
          break


