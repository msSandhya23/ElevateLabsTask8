

print("Welcome to SimpleBot! Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower().strip()

    
    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I assist you today?")
    
    
    
    elif user_input == "how are you":
        print("Bot: I'm doing great! How about you?")
    
    elif user_input == "what is your name":
        print("Bot: I am SimpleBot, your friendly chatbot built with if-else rules!")

    elif user_input == "help":
        print("Bot: You can ask me things like:\n- hi\n- how are you\n- what is your name\n- bye")

    
    elif user_input == "bye":
        print("Bot: Goodbye! Have a great day! 👋")
        break

    
    else:
        print("Bot: Sorry, I didn't understand that. Try typing 'help'.")
