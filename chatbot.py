from datetime import datetime

RESPONSES = {
    "hello": "Hi! Welcome. How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "how are you": "I'm doing well. Thanks for asking!",
    "what is your name": "I'm CodeAlphaBot, a simple Python chatbot.",
    "help": "You can greet me, ask my name, ask how I am, or ask for the time.",
    "bye": "Goodbye! Have a great day."
}

def chatbot():
    print("=== CODEALPHABOT ===")
    print("Type 'help' for options and 'exit' to close the chatbot.")

    while True:
        user_message = input("\nYou: ").strip().lower()

        if user_message == "exit":
            print("Bot: Goodbye! Have a great day.")
            break
        elif "time" in user_message:
            print("Bot:", datetime.now().strftime("The current time is %I:%M %p."))
        elif user_message in RESPONSES:
            print("Bot:", RESPONSES[user_message])
            if user_message == "bye":
                break
        else:
            print("Bot: Sorry, I don't understand that yet. Type 'help' to see what I can do.")

if __name__ == "__main__":
    chatbot()
