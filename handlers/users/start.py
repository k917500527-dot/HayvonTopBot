# from aiogram import types, filters, Router
# r=Router()
#
#     animal = msg.text.lower()
#
#     if animal == "sher":
#         await msg.answer_photo("https://www.peakpx.com/en/hd-wallpaper-desktop-wncos")
from aiogram import Router, types, filters, F
from aiogram.types import Message

r = Router()
@r.message(filters.Command("start" ,prefix="/"))
async def hello(msg: types.Message):
     await msg.answer("Menga ko'rmoqchi bo'lgan hayvoningiz nomini ayting")

@r.message(F.text)
async def animal_handler(message: Message):
    animal = message.text.lower()


    if animal == "sher":
        await message.answer_photo("https://tenor.com/search/babbar-sher-gifs")

    elif animal == "mushuk":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Image_of_cat.jpg")

    elif animal == "it" and animal == "kuchuk":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/DOG.jpg")

    elif animal == "quyon":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Rabbit_image.jpg")

    elif animal == "tulki":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Fox.jpg")

    elif animal == "bo'ri" and animal == "bori":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Wolf.jpggit ")

    elif animal == "maymun":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/MONkey.jpg")

    elif animal == "ayiq":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Bear.JPG")

    elif animal == "ilon":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/The_snake.jpg")

    elif animal == "sigir" and animal == "mol":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Cow.jpg")

    elif animal == "qo'y" and animal == "qoy":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Sheep.jpg")

    elif animal == "ot":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Horse.jpg")

    elif animal == "panda":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Panda.jpg")

    elif animal == "kengru":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Kangaroo.jpg")

    elif animal == "yo'lbars" and animal == "yolbars":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/A_Tiger.jpg")

    elif animal == "fil":
        await message.answer_photo("https://commons.wikimedia.org/wiki/Special:Redirect/file/Elephant.jpg")
