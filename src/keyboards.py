from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup


reply_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Python")],
        [KeyboardButton(text="Java")],
        [KeyboardButton(text="JavaScript")],
    ], 
    resize_keyboard=True, 
    
)


inline_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
    [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")],
    [InlineKeyboardButton(text="Документация Python", url="https://docs.python.org/3/")],
    [InlineKeyboardButton(text="Документация Java", url="https://docs.oracle.com/en/java/")],
    [InlineKeyboardButton(text="Документация JavaScript", url="https://developer.mozilla.org/en-US/docs/Web/JavaScript")]
])



play_again_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text="Сыграть снова", callback_data="start_quiz")]
])