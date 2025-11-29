import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

import random
import os

BOT_TOKEN = "8501041851:AAEDiln8kRhiyI52Rc0tPQccatD_ZT29CNM"


async def cmd_fact(message: Message):
    with open("facts.txt", "r", encoding="UTF8") as f:
        facts = [line.strip() for line in f if line.strip()]

        if os.path.exists("used.txt"):
            with open("used.txt", "r", encoding="UTF8") as f:
                used = (int(x) for x in f.read().split() if x.isdigit())

        else:
            used = set()

    if len(used) >= len(facts):
        used.clear()

    available = [i for i in range(len(facts)) if i not in used]

    index = random.choice(available)
    fact = facts[index]

    used.add(index)
    with open("used.txt", 'w', encoding="UTF8") as f:
        f.write(" ".join(str(i) for i in used ))

    return fact



async def cmd_start(message: Message) -> None:
    """
        Хендлер (обработчик) команды /start.
        Он вызывается, когда пользователь пишет /start боту.
        """
    # message.answer(...) — асинхронный метод отправки ответа пользователю
    await message.answer(
        "Привет! 👋\n"
        "Я бот с интересными фактами.\n"
        "Чтобы не надоедать, я буду слать тебе по одному интересному факту в день"
    )


async def daily_sender(bot:Bot):
    while True:
        await asyncio.sleep(24*60*60)

        if not os.path.exists("user.txt"):
            continue

        with open("user.txt", "r", encoding="utf8") as f:
            users = [int(uid) for uid in f.read().split() if uid.isdigit()]

            for user_id in users:
                try:
                    fact = await cmd_fact()
                    await bot.send_message(chat_id=user_id, text=f"💡 {fact}")
                except:
                    pass




async def main() -> None:
    """
        Точка входа для нашего бота.
        Здесь:
        - создаём объект Bot
        - создаём Dispatcher
        - регистрируем хендлеры
        - запускаем polling (бесконечный опрос Telegram-сервера)
        """

    # Создаём объект бота и передаём ему токен.
    # Параметр parse_mode можно будет добавить позже, если захотим Markdown/HTML.

    bot=Bot(token=BOT_TOKEN)

    # Dispatcher — это "мозг" бота, который распределяет входящие апдейты по хендлерам
    dp= Dispatcher()

    # Регистрируем хендлер для команды /start
    # dp.message.register(...) — говорим диспетчеру:
    # "когда придёт сообщение с фильтром CommandStart(), зови функцию cmd_start"
    dp.message.register(cmd_start, CommandStart())

    dp.message.register(cmd_fact, Command("fact"))

    # Запускаем фоновую задачу автоотправки
    asyncio.create_task(daily_sender(bot))

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
