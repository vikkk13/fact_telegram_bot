import asyncio
import random
import os

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

BOT_TOKEN = os.getenv("BOT_TOKEN")  # <-- токен в переменную окружения


def get_fact() -> str:
    with open("facts.txt", "r", encoding="utf-8") as f:
        facts = [line.strip() for line in f if line.strip()]

    used = set()
    if os.path.exists("used.txt"):
        with open("used.txt", "r", encoding="utf-8") as f:
            used = {int(x) for x in f.read().split() if x.isdigit()}

    if len(used) >= len(facts):
        used.clear()

    available = [i for i in range(len(facts)) if i not in used]
    index = random.choice(available)

    used.add(index)
    with open("used.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(map(str, used)))

    return facts[index]


def save_user(user_id: int) -> None:
    users = set()
    if os.path.exists("user.txt"):
        with open("user.txt", "r", encoding="utf-8") as f:
            users = {int(x) for x in f.read().split() if x.isdigit()}

    users.add(user_id)
    with open("user.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(map(str, users)))


async def cmd_start(message: Message) -> None:
    save_user(message.from_user.id)
    await message.answer(
        "Привет! 👋\n"
        "Я бот с интересными фактами.\n"
        "Я буду слать тебе по одному факту в день.\n"
        "Можешь проверить прямо сейчас командой /fact"
    )


async def cmd_fact(message: Message) -> None:
    fact = get_fact()
    await message.answer(f"💡 {fact}")


async def daily_sender(bot: Bot):
    while True:
        await asyncio.sleep(24 * 60 * 60)

        if not os.path.exists("user.txt"):
            continue

        with open("user.txt", "r", encoding="utf-8") as f:
            users = [int(uid) for uid in f.read().split() if uid.isdigit()]

        for user_id in users:
            try:
                fact = get_fact()
                await bot.send_message(chat_id=user_id, text=f"💡 {fact}")
            except Exception as e:
                # хотя бы печать ошибки, чтобы понимать что происходит
                print("Send error:", user_id, e)


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.message.register(cmd_start, CommandStart())
    dp.message.register(cmd_fact, Command("fact"))

    asyncio.create_task(daily_sender(bot))
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
