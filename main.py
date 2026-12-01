import os
import telebot
from telebot import types

BUTTONS = ['New task', 'Tasks']
to_do_list = []

BOT_API_KEY = os.environ.get('BOT_API_KEY', "")
bot = telebot.TeleBot(BOT_API_KEY)

class Task:
    def __init__(self, name, task_day='', task_time=''):
        self.name = name
        self.day = task_day
        self.time = task_time

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    new_task_btn = types.KeyboardButton(text=BUTTONS[0])
    to_do_list_btn = types.KeyboardButton(text=BUTTONS[1])
    markup.row(to_do_list_btn, new_task_btn)
    bot.send_message(message.chat.id, f"Hi. Type '{BUTTONS[0]}' to add a new task or '{BUTTONS[1]}' to view all tasks.", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def answer(message):
    if message.text == BUTTONS[0]:
        bot.reply_to(message, "Enter your task")
    elif message.text == BUTTONS[1]:
        text_list = ''
        for i, task in enumerate(to_do_list):
            text_list += f'Task no. {i+1}. {task.name}\n'
        bot.reply_to(message, f"This is your to-do list\n{text_list}")
    else:
        new_task = Task(message.text)
        to_do_list.append(new_task)
        bot.send_message(message.chat.id, f"Added a new task:\n<b>{new_task.name}</b>", parse_mode='HTML')

bot.polling(non_stop=True, interval=0)