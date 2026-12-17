from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from src.keyboards import inline_buttons, play_again_keyboard, reply_buttons
from db.users import create_user, get_user
from db.results import get_score, save_result
from db.questions import get_all_questions
from db.stats import get_history,  get_hardest_question, get_top_users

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

@router.message(Command('score'))
async def cmd_score(message: Message):
    user = get_user(telegram_id=message.from_user.id)
    if not user:
        await message.answer("Сначала напиши команду /start")
    data = get_score(user_id=user["id"])
    await message.answer(f"Твой счет: {data["correct"]}/{data["total"]}")


@router.message(Command('history'))
async def cmd_history(message:Message):
    history = get_history(telegram_id=message.from_user.id)
    if not history:
        await message.answer("В БД ответов нету!")

    text = 'ПОследние ответы:n\n\n'
    for i, row in enumerate(history,1):
        mark = 'Верно' if row['is_correct'] else 'Неверно'
        text += f"{i}. {mark} - {row['question_text']}"

    await message.answer(text)





@router.message(Command("stats"))
async def cmd_stats(message: Message):
     hardest = get_hardest_question()
     top_users = get_top_users()
     text = "СТАТИСТИКА ВИКТОРИНЫ\n\n"
     if hardest:
        text += (
            "Самый сложный вопрос:\n"
            f"{hardest['question_text']}\n"
            f"Правильных ответов: {hardest['correct_answers']}\n"
            f"Всего ответов: {hardest['total_answers']}\n\n"
        )
     else:
         text += "Пока нет ответов на вопросы.\n\n"

     text += "ТОП-3 пользователей:\n"
    
     if top_users:
         for i, user in enumerate(top_users, start=1):
             name = user['username'] or str(user['telegram_id'])

             text += (
                f"{i}. {name} — "
                f"{user['correct_answers']} правильных ответов\n"
            )
     else:
         text += "Пока нет результатов.\n"

     await message.answer(text)




    



#FSM
#Старт викторины по инлайн кнопке
@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    questions = get_all_questions() # Тянем из БД
    print(questions[0])

    if not questions:
        await callback.message.answer("Вопросы нет в БД")
        return

    await state.update_data(index=0, score=0, questions=questions) # Сохраняю прогресс
    await state.set_state(Quiz.waiting_answer) # присвоение состояния
    await callback.message.answer(f"Вопрос 1: {questions[0]["question_text"]}")


@router.message(Quiz.waiting_answer, F.text, ~F.text.startswith("/"))
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]
    questions = data["questions"]
    user = get_user(telegram_id=message.from_user.id)
    q = questions[index]

    is_correct = message.text.lower() == q["correct_answer"]
    save_result(
        user_id=user["id"],
        question_id=q["id"],
        is_correct=is_correct
    )

    if is_correct:
        score += 1
        await message.answer('Правильно! +1')
    else:
        await message.answer(f"Неверно. Правильный ответ: {q["correct_answer"]}")

    index += 1
    if index >= len(questions):
        await message.answer(f"Викторина окончена!\n" f"Твой результат: {score}/{len(questions)}", reply_markup=play_again_keyboard)
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {questions[index]["question_text"]}")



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
