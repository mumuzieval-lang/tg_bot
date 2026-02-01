from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from user_state import UserState

class QuizManager:
    def __init__(self, quiz_data):
        self.quiz_data = quiz_data
        self.users = {}

    def get_user(self, user_id):
        if user_id not in self.users:
            self.users[user_id] = UserState()
        return self.users[user_id]

    def get_question(self, user_id):
        user = self.get_user(user_id)

        if user.current_question >= len(self.quiz_data.questions):
            return None

        q = self.quiz_data.questions[user.current_question]

        builder = InlineKeyboardBuilder()
        for i, option in enumerate(q["options"]):
            builder.add(
                InlineKeyboardButton(text=option, callback_data=str(i))
            )
        builder.adjust(1)  # 1 кнопка в ряд

        return q, builder.as_markup()

    def check_answer(self, user_id, answer_index):
        user = self.get_user(user_id)
        q = self.quiz_data.questions[user.current_question]

        if answer_index == q["correct"]:
            user.correct += 1
        else:
            user.wrong += 1

        user.current_question += 1

    # сброс прогресса пользователя
    def reset_user(self, user_id):
        self.users[user_id] = UserState()
