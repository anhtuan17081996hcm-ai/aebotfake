from telegram import Bot

def send_image(bot: Bot, chat_id: int, image_path: str, caption: str = ""):
    with open(image_path, 'rb') as img:
        bot.send_photo(chat_id=chat_id, photo=img, caption=caption)
def send_image(bot, chat_id, image_path):
    with open(image_path, "rb") as image_file:
        bot.send_photo(chat_id=chat_id, photo=image_file)
