from telegram import Update
from telegram.ext import ContextTypes

from database.queries import get_products


async def show_products(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    items = get_products()

    text = "Products:\n\n"

    for item in items:

        name, category, price = item

        text += (
            f"{name}\n"
            f"{category}\n"
            f"${price}\n\n"
        )

    await update.message.reply_text(text)