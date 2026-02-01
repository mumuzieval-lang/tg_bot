import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram import Router

from config import TOKEN
from quiz_data import QuizData
from quiz_manager import QuizManager

bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()

quiz_data = QuizData()
quiz = QuizManager(quiz_data)

# старт викторины
@router.message(Command("start"))
async def start(message: types.Message):
    quiz.reset_user(message.from_user.id)  # ✅ сброс прогресса
    result = quiz.get_question(message.from_user.id)

    if result is None:
        await message.answer("Вопросов нет")
        return

    q, keyboard = result
    await message.answer(
        q["question"],
        reply_markup=keyboard
    )

# обработка кнопок
@router.callback_query()
async def answer(callback: types.CallbackQuery):
    await callback.answer()
    quiz.check_answer(
        callback.from_user.id,
        int(callback.data)
    )

    result = quiz.get_question(callback.from_user.id)

    if result is None:
        user = quiz.get_user(callback.from_user.id)
        await callback.message.answer(
            f"Викторина окончена!\n"
            f"Правильных: {user.correct}\n"
            f"Неправильных: {user.wrong}\n\n"
            f"Чтобы пройти заново, напиши /start"
        )
        return

    q, keyboard = result
    await callback.message.answer(
        q["question"],
        reply_markup=keyboard
    )

async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
