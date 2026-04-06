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

while x:
    y = input("Say something. Say 'adios' to end the conversation: ")
    
    if y.lower() == "adios":
        print("Goodbye!")
        break
    else:
        response = chatbot.get_response(y)
        print(response)