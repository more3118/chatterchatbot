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

while(true):
    response = chatbot.get_response(input("Say Something. Leave Empty to Terminate the conversation"))
    if(response==""):
        break
    else:
        print(response)