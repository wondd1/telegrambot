import telebot
from config import BOT_TOKEN
from parser import get_rates

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.send_message(
        message.chat.id, 
        "Привет! Нажми /rates, чтобы узнать актуальный курс валют."
    )

# Реакция на команду /rates
@bot.message_handler(commands=["rates"])
def handle_rates(message):
    text = get_rates()  # Вызываем функцию из файла parser.py
    bot.send_message(message.chat.id, text)
