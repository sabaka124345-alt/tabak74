from aiogram.fsm.state import State, StatesGroup


class AddCategory(StatesGroup):
    name = State()


class AddBrand(StatesGroup):
    name = State()


class AddProduct(StatesGroup):
    category = State()
    brand = State()
    name = State()
    description = State()
    price = State()
    wholesale_price = State()
    wholesale_min_qty = State()
    stock = State()
    photo = State()


class EditProduct(StatesGroup):
    value = State()


class Checkout(StatesGroup):
    delivery = State()
    phone = State()
    address = State()
    comment = State()
    confirm = State()


class Broadcast(StatesGroup):
    content = State()
    confirm = State()