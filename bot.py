import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8942006002:AAGjkVIjt6i7fS2vc5iP0aVcRBfs4tmfWvs"

bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# ГЛАВНОЕ МЕНЮ
def main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📖 Инструкция", callback_data="info")],
        [InlineKeyboardButton(text="🛍 Товары", callback_data="products")],
        [InlineKeyboardButton(text="💎 Гемы", callback_data="gems")]
    ])

# НАЗАД
def back_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="main")]
    ])

# СТАРТ
@dp.message(F.text == "/start")
async def start(msg: Message):
    photo = FSInputFile("main.png")
    await msg.answer_photo(photo, caption="🔥 Добро пожаловать!\nВыберите раздел 👇", reply_markup=main_kb())

# ГЛАВНОЕ МЕНЮ
@dp.callback_query(F.data == "main")
async def main(call: CallbackQuery):
    await call.answer()
    photo = FSInputFile("main.png")
    await call.message.answer_photo(photo, caption="🔥 Главное меню", reply_markup=main_kb())

# ИНСТРУКЦИЯ
@dp.callback_query(F.data == "info")
async def info(call: CallbackQuery):
    await call.answer()
    text = """
📖 <b>Инструкция</b>

✨ Зайдите в раздел <b>Товары</b>  
✨ Выберите то, что вам нравится  
✨ Оплатите по реквизитам  
✨ Отправьте скрин менеджеру  

⚠️ <b>ВАЖНО:</b>  
🇺🇸 Работаем только с USA аккаунтами  
⚡ Возможен небольшой шанс возврата  

💳 Оплата: <b>220432114281364</b>  
📩 После оплаты: <b>@www1707</b>
"""
    await call.message.answer(text, reply_markup=back_kb())

# ТОВАРЫ
@dp.callback_query(F.data == "products")
async def products(call: CallbackQuery):
    await call.answer()
    photo = FSInputFile("donate.png")

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎁 Brawl Pass Plus (подарком) - 350₽", callback_data="gift")],
        [InlineKeyboardButton(text="🏪 Brawl Pass Plus (store) - 400₽", callback_data="store")],
        [InlineKeyboardButton(text="🔥 Pro Pass (store) - 450₽", callback_data="pro")],
        [InlineKeyboardButton(text="📦 Другие товары", callback_data="other")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="main")]
    ])

    await call.message.answer_photo(photo, caption="🛍 Выберите товар 👇", reply_markup=kb)

# GIFT
@dp.callback_query(F.data == "gift")
async def gift(call: CallbackQuery):
    await call.answer()
    photo = FSInputFile("brawlpassgift.png")

    text = """
🎁 <b>Brawl Pass Plus (подарком) — 350₽</b>

🇺🇸 ТОЛЬКО НА USA АККАУНТЫ!

⚡ Условия:
• Аккаунт 16+ лет  
• Добавить в друзья на 1 день  
• Возможен минус по гемам  

💳 Оплата: 220432114281364  
📩 После оплаты: @www1707
"""

    await call.message.answer_photo(photo, caption=text, reply_markup=back_kb())

# STORE
@dp.callback_query(F.data == "store")
async def store(call: CallbackQuery):
    await call.answer()
    photo = FSInputFile("brawlpasssp.png")

    text = """
🏪 <b>Brawl Pass Plus (store) — 400₽</b>

🇺🇸 ТОЛЬКО USA АККАУНТЫ!

⚡ Условия:
• Регион USA  
• Платежка FastSpring  
• Возможен минус  

💳 Оплата: 220432114281364  
📩 После оплаты: @www1707
"""

    await call.message.answer_photo(photo, caption=text, reply_markup=back_kb())

# PRO
@dp.callback_query(F.data == "pro")
async def pro(call: CallbackQuery):
    await call.answer()
    photo = FSInputFile("propass.png")

    text = """
🔥 <b>Pro Pass (store) — 450₽</b>

🇺🇸 ТОЛЬКО USA АККАУНТЫ!

⚡ Условия:
• Регион USA  
• Возможен минус  

💳 Оплата: 220432114281364  
📩 После оплаты: @www1707
"""

    await call.message.answer_photo(photo, caption=text, reply_markup=back_kb())

# ДРУГИЕ ТОВАРЫ
@dp.callback_query(F.data == "other")
async def other(call: CallbackQuery):
    await call.answer()

    text = """
📦 <b>Любые товары из Supercell Store</b>

✨ Напишите менеджеру и укажите товар  
📩 @www1707  

💳 Оплата: 220432114281364
"""

    await call.message.answer(text, reply_markup=back_kb())

# ГЕМЫ
@dp.callback_query(F.data == "gems")
async def gems(call: CallbackQuery):
    await call.answer()
    photo = FSInputFile("gems.png")

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💎 80 гемов", callback_data="g1")],
        [InlineKeyboardButton(text="💎 170 + 17 гемов", callback_data="g2")],
        [InlineKeyboardButton(text="💎 360 + 36 гемов", callback_data="g3")],
        [InlineKeyboardButton(text="💎 950 + 95 гемов", callback_data="g4")],
        [InlineKeyboardButton(text="💎 2000 + 200 гемов", callback_data="g5")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="main")]
    ])

    await call.message.answer_photo(photo, caption="💎 Выберите пак 👇", reply_markup=kb)

# ОБЩИЙ ТЕКСТ ДЛЯ ГЕМОВ
def gems_text(name):
    return f"""
💎 <b>{name}</b>

🇺🇸 ТОЛЬКО USA АККАУНТЫ!

⚡ Условия:
• Регион USA  
• FastSpring  
• Возможен минус  

💳 Оплата: 220432114281364  
📩 После оплаты: @www1707
"""

# ГЕМЫ ОБРАБОТКА
@dp.callback_query(F.data == "g1")
async def g1(call: CallbackQuery):
    await call.answer()
    await call.message.answer_photo(FSInputFile("gems80.png"), caption=gems_text("80 гемов"), reply_markup=back_kb())

@dp.callback_query(F.data == "g2")
async def g2(call: CallbackQuery):
    await call.answer()
    await call.message.answer_photo(FSInputFile("gems170.png"), caption=gems_text("170 + 17 гемов"), reply_markup=back_kb())

@dp.callback_query(F.data == "g3")
async def g3(call: CallbackQuery):
    await call.answer()
    await call.message.answer_photo(FSInputFile("gems360.png"), caption=gems_text("360 + 36 гемов"), reply_markup=back_kb())

@dp.callback_query(F.data == "g4")
async def g4(call: CallbackQuery):
    await call.answer()
    await call.message.answer_photo(FSInputFile("gems950.png"), caption=gems_text("950 + 95 гемов"), reply_markup=back_kb())

@dp.callback_query(F.data == "g5")
async def g5(call: CallbackQuery):
    await call.answer()
    await call.message.answer_photo(FSInputFile("gems2000.png"), caption=gems_text("2000 + 200 гемов"), reply_markup=back_kb())

# ЗАПУСК
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())