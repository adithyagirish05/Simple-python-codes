while True:
    user = input("You: ").lower()
    if "hello" in user:
        print("Bot: Hi there!")
    elif "bye" in user:
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: I don't understand.")