from telegram import Update
from telegram.ext import ContextTypes

from database.queries import search_product


async def search(update: Update,
                 context: ContextTypes.DEFAULT_TYPE):

    context.user_data["search"] = True

    await update.message.reply_text(
        "Send product name:"
    )