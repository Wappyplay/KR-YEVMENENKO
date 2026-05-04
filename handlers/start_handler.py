from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from database.queries import create_user

_seen_users = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id

    context.user_data.clear()

    if user_id in _seen_users:
        await update.message.reply_text("🎸 Welcome back!")
        return

    _seen_users.add(user_id)

    create_user(user_id, user.first_name)

    keyboard = [
        ["🛍 Products", "🔍 Search"],
        ["🛒 Cart", "🤖 AI"]
    ]

    await update.message.reply_text(
        "🎸 Welcome to Music Shop!",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )