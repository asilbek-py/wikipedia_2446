from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class WikiStates(StatesGroup):
    til = State()
    savol = State()