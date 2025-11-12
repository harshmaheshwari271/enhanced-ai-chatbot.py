# Enhanced AI Chatbot
# Hello AI Project - Introduction to AI & Setting Up Dev Tools

print("🤖 Hello! I'm your AI Chatbot.")
print("Let's have a chat! (Type 'bye' anytime to exit.)")

# Main chat loop
while True:
    user_input = input("\nYou: ").lower()

    # Exit condition
    if user_input in ["bye", "exit", "quit"]:
        print("Chatbot: Goodbye! Have a great day 😊")
        break

    # Emotion-based responses
    elif "happy" in user_input:
        print("Chatbot: Yay! I'm happy that you're feeling good 😄")

    elif "sad" in user_input:
        print("Chatbot: Oh no 😢. I'm here if you want to talk about it.")

    elif "angry" in user_input:
        print("Chatbot: Take a deep breath 😤. Want to tell me what happened?")

    elif "bored" in user_input:
        print("Chatbot: Let's change that! Want to hear a joke or fun fact?")

    # Conversation topics
    elif "joke" in user_input:
        print("Chatbot: Why don’t robots have brothers? Because they all share the same motherboard! 😂")

    elif "fact" in user_input:
        print("Chatbot: Did you know? The first computer bug was an actual moth stuck in a computer in 1947!")

    elif "weather" in user_input:
        print("Chatbot: I can’t see outside, but I hope it’s nice where you are ☀️")

    elif "name" in user_input:
        print("Chatbot: I’m called Chatty! What’s your name?")

    elif "your name" in user_input:
        print("Chatbot: I’m Chatty, your AI buddy! 🤖")

    else:
        print("Chatbot: Hmm... I didn’t quite get that. Can you say it differently?")

    # Option to continue or stop
    repeat = input("\nDo you want to keep chatting? (yes/no): ").lower()
    if repeat != "yes":
        print("Chatbot: Okay! Talk to you later 👋")
        break
