from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command


from src.keyboards import reply_buttons, inline_buttons


router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой бот.",
        reply_markup=reply_buttons
    )
    print(f"команду старт вызвал пользователь {message.from_user.full_name}")
                  
@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start - приветствие по имени\n"
        f"/about - информация о боте\n"
        f"/help - список команд",
        reply_markup=inline_buttons
    )

@router.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        'Привет! Я Telegram-бот.\n'
        'Я умею здороваться, отвечать на сообщения.'
    )






@router.message(Command("start"))
async def cmd_group(message: Message):
    await message.answer("Привет! Выбери язык программирование:", 
                         reply_markup=reply_buttons)






@router.message(F.text == "Python")
async def python_info(message: Message):
    await message.answer(
        "Python - это высокоуровневый язык программирования, "
        "который используется для разработки веб-приложений, "
        "научных вычислений, искусственного интеллекта и многого другого."
    )



@router.message(F.text == "Java")
async def java_info(message: Message):
    await message.answer(
        "Java - это объектно-ориентированный язык программирования, "
        "Используется для разработки приложений и корпоративных систем."
    )




@router.message(F.text == "JavaScript")
async def javascript_info(message: Message):
    await message.answer(
        "JavaScript - это язык программирования, который используется "
        "для создания интерактивных веб-страниц и веб-приложений."
    )




@router.message(Command("docs"))
async def cmd_docs(message: Message):
    await message.answer(
        "Выберите язык, чтобы перейти к официальной документации:",
        reply_markup=inline_buttons
    )






@router.message(F.text.lower() == 'группа')
async def cmd_group(message: Message):
    await message.answer("Твоя группа это 72-1")



@router.message(F.text.lower() == 'пока')
async def cmd_bye(message: Message):
    await message.answer('До свидания! Буду ждать тебя снова!')

@router.message()
async def echo(message: Message):
    await message.answer(f"Ты написал: {message.text}")
