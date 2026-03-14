from chatterbot import ChatBot

chatbot = ChatBot("Bilgin")

print("Chatbot hazır! Çıkmak için 'quit' yazın.")
while True:
    user_input = input("Sen: ")
    if user_input.lower() == "quit":
        break
    response = chatbot.get_response(user_input)
    print(f"Bot: {response}")
