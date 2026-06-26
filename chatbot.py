print("Hello! I am your friendly chatbot.")
name = input("What is your name? ")

print(f"Nice to meet you, {name}! How can I help you today?")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print(f"Chatbot: Goodbye {name}! Have a great day!")
        break

    elif "weather" in user_input:
        print("Chatbot: The weather today is sunny with a light breeze.")

    elif "school" in user_input or "class" in user_input:
        print("Chatbot: School can be tough, but staying organized helps a lot.")

    elif "food" in user_input or "restaurant" in user_input:
        print("Chatbot: I recommend trying a local Italian restaurant. The pasta is great!")

    else:
        print("Chatbot: I'm not sure how to respond to that, but I'm learning!")
