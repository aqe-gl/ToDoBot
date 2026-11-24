import os
import telebot

BOT_API_KEY = os.environ.get('BOT_API_KEY', "")
bot = telebot.TeleBot(BOT_API_KEY)

bot.polling(non_stop=True, interval=0)