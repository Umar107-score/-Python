import telebot

from telebot import types

TOKEN = '8263973517:AAEeIywElAz7BofX7coWMxTXR7fz1IgTQnU'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn_action = types.KeyboardButton('Действие')
    btn_info = types.KeyboardButton('Инфо')

    keyboard.add(btn_action, btn_info)

    bot.send_message(
        message.chat.id,
        'Привет \n я простой бот с логикой и кнопками',
        reply_markup=keyboard
    )


@bot.message_handler(func=lambda message: message.text == "Действие")
def action(message):
    inline = types.InlineKeyboardMarkup()

    btn_yes = types.InlineKeyboardButton(
        text='Да',
        callback_data='Yes'
    )

    btn_no = types.InlineKeyboardButton(
        text='Нет',
        callback_data='No'
    )

    inline.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        'Ты натурал ?',
        reply_markup=inline
    )


@bot.message_handler(func=lambda message: message.text == 'Инфо')
def info(message):
    bot.send_message(
        message.chat.id,
        'Информация \n'
        'Reply + Inline кнопки \n'
        'CallBack - логика \n'
        'подходит для маленького проекта'
    )



@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == 'Yes':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text='Отлично ты натурал!'
        )

    elif call.data == 'No':
        bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text='Со мной не здоровайся!'
        )

bot.polling()        