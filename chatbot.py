def chatbot():
    print("🤖 Chatbot: Hello! I'm your friendly assistant.")
    print("Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi"]:
            print("🤖 Chatbot: Hi there!")
        elif user_input in ["how are you", "how are you doing"]:
            print("🤖 Chatbot: I'm just a program, but I'm doing great! How about you?")
        elif user_input in ["fine", "good", "great"]:
            print("🤖 Chatbot: Glad to hear that!")
        elif user_input in ["what is your name", "who are you"]:
            print("🤖 Chatbot: I'm a simple chatbot created with Python.")
        elif user_input == "good for you":
            print("🤖 Chatbot: Thank you. You are too kind")
        elif user_input == "is there anything you can do":
            print("🤖 Chatbot: I could try answering you to the best of my ability")
        elif user_input == "bye":
            print("🤖 Chatbot: Goodbye! Have a nice day! 👋")
            break
        else:
            print("🤖 Chatbot: Sorry, I didn’t understand that.")

# Run the chatbot
chatbot()