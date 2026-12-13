from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from src.keyboards import inline_buttons, play_again_keyboard, reply_buttons
from db.users import create_user
from src.questions import QUSTIONS

router = Router()


class Quiz(StatesGroup):
    waiting_answer= State()




@router.message(CommandStart())
async def cmd_start(message: Message):
    user = create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.full_name
    )
    await message.answer(
        f"Привет, {message.from_user.full_name}!\n Я твой бот. Вот такой ответ от БД: {user} ",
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


@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    await state.update_data(index=0, score=0)
    await state.set_state(Quiz.waiting_answer)
    await callback.message.answer(f"Вопрос 1: {QUSTIONS[0]['q']}")




@router.message(Quiz.waiting_answer)
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]


    if message.text.lower() == QUSTIONS[index]['a']:
        score += 1
        await message.answer('Правильно! +1')
    else:
        await message.answer(f"Неверно. Правильный ответ: {QUSTIONS[index]['a']}")

    index += 1
    if index >=len(QUSTIONS):
        await message.answer(f"Викторина окончена!\n" f"Твой результат: {score}/{len(QUSTIONS)}", reply_markup=play_again_keyboard)
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {QUSTIONS[index]['q']}")



@router.message(F.text.lower() == 'группа')
async def cmd_group(message: Message):
    await message.answer("Твоя группа это 72-1")



@router.message(F.text.lower() == 'пока')
async def cmd_bye(message: Message):
    await message.answer('До свидания! Буду ждать тебя снова!')





@router.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        'Привет! Я Telegram-бот.\n'
        'Я умею здороваться, отвечать на сообщения.'
    )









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
