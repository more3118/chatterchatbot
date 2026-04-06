from chatterbot.trainers import ListTrainer
from chatterbot import ChatBot
chatbot = ChatBot("AI Buddy")

conversation = [
    "Hello",
    "Hi there!",
    "How are you doing?",
    "I'm doing great.",
    "That is good to hear",
    "Thank you.",
    "You're welcome.",
    "Hello Fellow AI Student",
    "Lets Continue on this journey to learn AI together",
    "Have a great day fellow AI learner"
]

trainer = ListTrainer(chatbot)

trainer.train(conversation)
print("Chat Bot Starting")
x = True
while(x==True):
    if(x==False):
        break
    else:
        response = chatbot.get_response(input("Say Something. Leave Empty to Terminate the conversation"))
        if(input==""):
            x==False
        else:    
            print(response)