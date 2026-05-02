import telebot

TOKEN = "8662012050:AAGZddW24JjhcOT0zOm9-D6FUZPpEFBWnEY"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['hello'])
def hello(message):
    bot.send_message(message.chat.id, "Привет, друг!")

bot.polling()