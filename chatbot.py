
import random

def get_response(user_input):
    
    text = user_input.lower().strip()

    responses = {
        "greetings": {
            "keywords": ["hi", "hey", "hello"],
            "replies": ["Hi there! 👋", "Hey! what's app", "Hello! Nice to meet you."]
        },
        "status": {
            "keywords": ["how are you", "how's it going"],
            "replies": ["I'm fine thanks for asking!", "good"]
        },
        "identity": {
            "keywords": ["name", "who are you"],
            "replies": ["I'm your friendly chatbot.You can call me Gem-Lite.", "I'm a simple bot with a big heart."]
        }
    }

    for intent, data in responses.items():
        if any(word in text for word in data["keywords"]):
            return random.choice(data["replies"])

    
    if text in ["bye", "exit", "goodbye"]:
        return "keep in touch! See you next time. 👋"


print("✨ Bot is online! (Type 'bye' to quit) ✨")

while True:
    try:
        user_message = input("You: ")
        if not user_message.strip():
            continue
            
        response = get_response(user_message)
        print(f"Bot: {response}")

        if user_message.lower().strip() in ["bye", "exit", "goodbye"]:
            break
    except KeyboardInterrupt:
        print("\nBot: Forced shutdown. Goodbye!")
        break