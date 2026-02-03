# Basic Chatbot
# Project by: Anishka Sharma

import datetime

def get_time():
    return datetime.datetime.now().strftime("%H:%M:%S")

def get_date():
    return datetime.datetime.now().strftime("%d-%m-%Y")

def chatbot_response(user_input, user_name):
    user_input = user_input.lower()

    if user_input in ["hi", "hello", "hey"]:
        return f"Hello {user_name}! How can I help you today?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    elif "time" in user_input:
        return f"The current time is {get_time()}"

    elif "date" in user_input:
        return f"Today's date is {get_date()}"

    elif "your name" in user_input:
        return "I am a Python-based basic Chatbot."

    elif "help" in user_input:
        return "You can ask me about time, date, greetings, or type bye to exit."

    elif user_input in ["bye", "exit", "quit"]:
        return "exit"

    else:
        return "Sorry, I didn't understand that. Please try again."

def main():
    print("🤖 Chatbot Activated")
    print("--------------------")

    user_name = input("Bot: What's your name? \nYou: ")
    print(f"Bot: Nice to meet you, {user_name}! any doubt just say or Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input, user_name)

        if response == "exit":
            print("Bot: Goodbye! Have a great day 👋")
            break
        else:
            print("Bot:", response)

# Run the chatbot
main()
