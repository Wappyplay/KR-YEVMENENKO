from telegram import ReplyKeyboardMarkup


def main_menu():
    keyboard = [
        ["🛍 Products"],
        ["🔍 Search"],
        ["🛒 Cart"],
        ["🤖 AI"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)