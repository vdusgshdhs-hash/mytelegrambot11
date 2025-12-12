import asyncio
from aiogram import Bot, Dispatcher, types

# ---------- НАСТРОЙКИ ----------
TOKEN = "8534154653:AAHwpW2sr27V9SQA95zaiMo-GVQiAHJ39No"  # токен твоего бота
OWNER_ID = 8189858389  # твой Telegram ID

# ---------- ИНИЦИАЛИЗАЦИЯ ----------
bot = Bot(token=TOKEN)
dp = Dispatcher()

# ---------- ОБРАБОТКА СООБЩЕНИЙ ----------
@dp.message()
async def relay_message(message: types.Message):
    # Пересылаем тебе
    await bot.send_message(
        OWNER_ID,
        f"Сообщение от @{message.from_user.username or 'без ника'}:\n{message.text}"
    )

    # Ответ отправителю
    await message.answer("Сообщение доставлено! ✅")

# ---------- ЗАПУСК БОТА ----------
if __name__ == "__main__":
    print("Бот запущен...")
    asyncio.run(dp.start_polling(bot))
