from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
quest={"убери мусор":3 , "проехай на велосипеде 2 км":6 , "посади дерево":4 , "отсортируй свой мусор":3}
def gen_markup():
    markup = InlineKeyboardMarkup()
    markup.row_width = 2
    markup.add(InlineKeyboardButton("выполнить✅", callback_data="cb_yes"),
                               InlineKeyboardButton("отказаться❌", callback_data="cb_no"))
    return markup