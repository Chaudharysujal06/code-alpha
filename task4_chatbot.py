def get_bot_reply(user_message):
    msg = user_message.strip().lower()

    if msg in ("hello", "hi", "hey"):
        return "Hi!"
    elif msg in ("how are you", "how are you?"):
        return "I'm fine, thanks!"
    elif msg in ("what is your name", "who are you"):
        return "I'm a simple rule-based Python chatbot."
    elif msg in ("bye", "goodbye", "exit"):
        return "Goodbye!"
    else:
        return (
            "Sorry, I didn't understand that. "
            "Try 'hello', 'how are you', or 'bye'."
        )


def run_chatbot():
    print("=== Basic Rule-Based Chatbot ===")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ")
        reply = get_bot_reply(user_input)
        print(f"Bot: {reply}")

        if user_input.strip().lower() in ("bye", "goodbye", "exit"):
            break


if __name__ == "__main__":
    run_chatbot()
