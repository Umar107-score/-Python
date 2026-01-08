
import telebot
from telebot import types 

TOKEN = '8574085348:AAFxWodWd82CZns-gURvbOc9nGQUjvWj6yQ'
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

@bot.message_handler(func=lambda message: message.text == "Инфо")
def info(message):
    inline = types.InlineKeyboardMarkup()

    btn_yes = types.InlineKeyboardButton(
        text='Да',
        callback_data='Info_Yes'
    )

    btn_no = types.InlineKeyboardButton(
        text='Нет',
        callback_data='Info_No'
    )

    inline.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        'Ты хочешь узнать обо мне Информацию?',
        reply_markup=inline
    )


@bot.message_handler(func=lambda message: message.text == "Действие")
def action(message):
    inline = types.InlineKeyboardMarkup()

    btn_yes = types.InlineKeyboardButton(
        text='Да',
        callback_data='Cation_Yes'
    )

    btn_no = types.InlineKeyboardButton(
        text='Нет',
        callback_data='Cation_No'
    )

    inline.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        'Ты хочешь с мной познокомиться?',
        reply_markup=inline
    )



@bot.callback_query_handler(func=lambda call: True)
def callback_all(call):
    if call.data == 'Info_Yes':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text='Я бот созданный в Python я очень умный меня создал Умар Табылбеков в группе 93 и ему 11!'
        )
    elif call.data == 'Info_No':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text='Тебе не интересно? Ты это зря'
        )
    elif call.data == 'Cation_Yes':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text='Отлично! Я расскажу о себе: я телеграм-бот, созданный в Python...'
        )
    elif call.data == 'Cation_No':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text='Ну и не здоровайся, вредина!'
        )

bot.polling()
