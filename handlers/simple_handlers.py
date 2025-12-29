from multiprocessing.connection import answer_challenge

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.filters import Command, StateFilter
from pydantic.v1 import FrozenSetMinLengthError

from orphoepy.db.dp import get_rand_word
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.fsm.state import StatesGroup, State
router = Router()
answer = None

class States(StatesGroup):
    on_practice = State()
@router.message(Command("stop"))
@router.message(Command("start"), StateFilter(None))
async def on_start(message: Message, state:FSMContext):
    await state.clear()
    await message.answer("Привет, это бот для тренировки орфоэпии;\n"
                   "Выбирай слоги на которые падает ударение\n"
                   "введи /practice чтобы начать практиковаться")


@router.message(Command("practice"))
async def on_practice(message: Message, state: FSMContext):
    global answer
    word = get_rand_word()
    kb = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=str(item+1)) for item in range(word[1])]], resize_keyboard=True)
    answer = word[2]
    await state.set_state(States.on_practice)
    await message.answer(word[0], reply_markup=kb)

@router.message(F.text.in_({"1", "2", "3", "4", "5", "6", "7", "8", "9"}), States.on_practice)
async def answer(message: Message, state: FSMContext):
    global answer
    print(message.text, answer)
    if str(message.text) == str(answer):
        await message.answer("Правильно!")
    else:
        await message.answer(f"Неравильно(, правильный ответ: {answer}")
    await on_practice(message, state)

