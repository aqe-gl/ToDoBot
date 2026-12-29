import os
import telebot
from telebot import types

BUTTONS = ['New task', 'Tasks']
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
to_do_list = []
TIME_START = 7
TIME_END = 21

BOT_API_KEY = os.environ.get('BOT_API_KEY', "")
bot = telebot.TeleBot(BOT_API_KEY)

class Task:
    def __init__(self, name, task_day='', task_time=''):
        self.name = name
        self.day = task_day
        self.time = task_time

def add_new_task(message):
    bot.reply_to(message, "Enter your task")

def print_to_do(message):
    text_list = ''
    if len(to_do_list) == 0:
        text_list = 'No tasks yet'
    else:
        for i, task in enumerate(to_do_list):
            text_list += (f'Task no. {i + 1}. {task.name}\n'
                          f'{task.day} • {task.time}\n')
    bot.reply_to(message, f"This is your to-do list\n{text_list}")

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    new_task_btn = types.KeyboardButton(text=BUTTONS[0])
    to_do_list_btn = types.KeyboardButton(text=BUTTONS[1])
    markup.row(to_do_list_btn, new_task_btn)
    bot.send_message(message.chat.id, f"Hi. Type '{BUTTONS[0]}' to add a new task or '{BUTTONS[1]}' to view all tasks.", reply_markup=markup)

@bot.message_handler(commands=['newtask'])
def new_task(message):
    add_new_task(message)

@bot.message_handler(commands=['tasks'])
def view_tasks(message):
    print_to_do(message)

@bot.message_handler(commands=['help'])
def answer_help(message):
    bot.send_message(message.chat.id, "Hi. Here's the list of available commands:"
                                      "\n/start - start bot"
                                      "\n/help - view all available commands"
                                      "\n/newtask - add a new task"
                                      "\n/tasks - view all tasks")

@bot.message_handler(content_types=['text'])
def answer(message):
    if message.text == BUTTONS[0]:
        add_new_task(message)
    elif message.text == BUTTONS[1]:
        print_to_do(message)
    else:
        new_task = Task(message.text)
        to_do_list.append(new_task)
        print(to_do_list)
        bot.send_message(message.chat.id, f"Added a new task:\n<b>{new_task.name}</b>", parse_mode='HTML')
        keyboard = types.InlineKeyboardMarkup(row_width=4)
        keyboard_buttons = []
        for day in WEEKDAYS:
            day_btn = types.InlineKeyboardButton(text=day, callback_data=day)
            keyboard_buttons.append(day_btn)
        keyboard.add(*keyboard_buttons)
        bot.send_message(message.chat.id, "Choose a day", reply_markup=keyboard)

        keyboard_time = types.InlineKeyboardMarkup(row_width=5)
        keyboard_buttons_time = []
        for time in range(TIME_START, TIME_END + 1):
            time_str = f"{time}:00"
            time_btn = types.InlineKeyboardButton(time_str, callback_data=f"time_select{time_str}")
            keyboard_buttons_time.append(time_btn)
        keyboard_time.add(*keyboard_buttons_time)
        bot.send_message(message.chat.id, "Choose a time", reply_markup=keyboard_time)


@bot.callback_query_handler(func=lambda call: call.data in WEEKDAYS)
def day_select(call):
    print(call)
    if len(to_do_list) > 0:
        to_do_list[-1].day = call.data
        bot.edit_message_text(f"Scheduled for {call.data}", call.message.chat.id, call.message.message_id)
    else:
        pass
    bot.answer_callback_query(call.id)
    print("Choice of day")

@bot.callback_query_handler(func=lambda call: call.data[0:11] == "time_select")
def time_select(call):
    if len(to_do_list) > 0:
        to_do_list[-1].time = call.data[11:]
        bot.edit_message_text(f"Scheduled for {call.data[11:]}", call.message.chat.id, call.message.message_id)

    bot.answer_callback_query(call.id)
    print("Choice of time")

bot.polling(non_stop=True, interval=0)