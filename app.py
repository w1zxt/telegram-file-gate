import os,asyncio
from pathlib import Path
from urllib.parse import urlsplit
from aiogram import Bot,Dispatcher,F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton,FSInputFile
from aiogram.exceptions import TelegramAPIError

def allowed(status,is_member=False):
    return status in {"creator","administrator","member"} or (status=="restricted" and is_member)

def build_dispatcher(channel,invite,file_path=None,link=None):
    if bool(file_path)==bool(link): raise ValueError("Configure exactly one file or link")
    if link and urlsplit(link).scheme!="https": raise ValueError("Use HTTPS")
    if urlsplit(invite).scheme!="https": raise ValueError("Use HTTPS invite")
    if file_path and not Path(file_path).is_file(): raise ValueError("File missing")
    dp=Dispatcher()
    keyboard=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Подписаться",url=invite)],[InlineKeyboardButton(text="Проверить подписку",callback_data="check")]])
    @dp.message(CommandStart(),F.chat.type=="private")
    async def start(message):
        await message.answer("Подпишитесь на канал и нажмите проверку.",reply_markup=keyboard)
    @dp.callback_query(F.data=="check",F.message.chat.type=="private")
    async def check(callback,bot:Bot):
        await callback.answer()
        try:
            member=await bot.get_chat_member(channel,callback.from_user.id)
            if not allowed(member.status,getattr(member,"is_member",False)):
                await callback.message.answer("Подписка не найдена.",reply_markup=keyboard);return
            if file_path: await callback.message.answer_document(FSInputFile(file_path))
            else: await callback.message.answer(link)
        except TelegramAPIError:
            await callback.message.answer("Не удалось выполнить проверку или выдачу. Попробуйте позже.")
    return dp
async def main():
    channel=os.environ["CHANNEL_ID"]
    if channel.lstrip("-").isdigit(): channel=int(channel)
    dp=build_dispatcher(channel,os.environ["CHANNEL_URL"],os.getenv("REWARD_FILE"),os.getenv("REWARD_URL"))
    async with Bot(os.environ["BOT_TOKEN"]) as bot: await dp.start_polling(bot)
if __name__=="__main__": asyncio.run(main())
