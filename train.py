from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

chatbot = ChatBot("Bilgin")
trainer = ChatterBotCorpusTrainer(chatbot)

trainer.train("data/")

print("Eğitim tamamlandı!")
