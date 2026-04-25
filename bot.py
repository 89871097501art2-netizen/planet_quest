import telebot
import random
from logic import gen_markup,quest
from config import token
bot = telebot.TeleBot(token)
users_score={}
users_quest={}
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    if message.from_user.id not in users_score :
        bot.reply_to(message, """ здраствуй мечтатель улучшить 🌍планету🌏 своими маленькими делами """)
        users_score[message.from_user.id]=0
    if message.from_user.id not in users_quest:
        users_quest[message.from_user.id] = None
    bot.send_message(message.chat.id , f"ваш счёт 📊 ={users_score[message.from_user.id ]}" )
    if not users_quest[message.from_user.id] :
        users_quest[message.from_user.id]=random.choice(list(quest.keys()))
    bot.send_message(message.chat.id , f"ваш текущий квест📋 ={users_quest[message.from_user.id ]}",reply_markup=gen_markup() )


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.callback_query_handler(func=lambda call: True)
def echo_call(call):
    if call.data=="cb_yes" :
        user_quest=users_quest[call.message.from_user.id]
        bot.send_message(call.message.chat.id, f"прекрасно , вам начислено ={quest[user_quest]} очков📤")
        users_score[call.message.from_user.id] +=quest[users_quest[call.message.from_user.id]]
        bot.send_message(call.message.chat.id, f"ваш счёт 📊={users_score[call.message.from_user.id]}")
    users_quest[call.message.from_user.id]=random.choice(list(quest.keys()))
    bot.send_message(call.message.chat.id , f"ваш новый квест📋 ={users_quest[call.message.from_user.id ]}",reply_markup=gen_markup() )


bot.infinity_polling()
