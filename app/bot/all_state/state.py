# Импорты внешних библиотек
from aiogram.fsm.state import State, StatesGroup


class RegisterUser(StatesGroup):
    input_name = State() # Состояние для ввода имени пользователя
