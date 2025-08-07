# Simple Rule-Based Chatbot

print("Welcome to ChatBot!")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")
    elif "your name" in user_input:
        print("Bot: I'm a simple Python chatbot.")
    elif "how are you" in user_input:
        print("Bot: I'm just a program, but I'm functioning properly.")
    elif "bye" in user_input or "exit" in user_input:
        print("Bot: Goodbye! Have a great day!")
        break
    elif "help" in user_input:
        print("Bot: You can ask me basic questions like greetings, name, etc.")
    else:
        print("Bot: I'm not sure how to respond to that.")
