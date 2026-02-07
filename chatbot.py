# CONVERSATIONAL RULE-BASED CHATBOT

def chatbot_reply(message, user_name):
    message = message.lower()

    if message in ["hello", "hi", "hey"]:
        return f"Hello {user_name}! How can I help you today?"

    elif message in ["how are you", "how are you doing"]:
        return "I'm doing well, thanks for asking! How are you?"

    elif message in ["i am fine", "fine", "good", "i'm good"]:
        return "That's great to hear 🙂"

    elif message == "what is your name":
        return "I'm SimpleBot, your friendly chatbot."

    elif message == "what can you do":
        return "I can chat with you and answer simple questions."

    elif message in ["help", "options"]:
        return "You can say hello, ask how I am, or type bye to exit."

    elif message in ["thank you", "thanks"]:
        return "You're welcome! Happy to help 😊"

    elif message in ["bye", "goodbye", "exit"]:
        return f"Goodbye {user_name}! Have a nice day 🌟"

    else:
        return "Sorry, I didn't understand that. Try saying 'help'."

# -------- MAIN PROGRAM --------

print("🤖 Welcome to SimpleBot")
name = input("What's your name? ")

print(f"Nice to meet you, {name}! Type 'bye' to exit.")

while True:
    user_input = input("\nYou: ")
    response = chatbot_reply(user_input, name)
    print("Bot:", response)

    if user_input.lower() in ["bye", "goodbye", "exit"]:
        break
