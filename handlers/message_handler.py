from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from database.queries import (
    get_categories,
    get_cart,
    search_product,
    create_order
)

from ai.ai_helper import ask_ai
from utils.anti_duplicate import is_duplicate
from utils.reset import reset_user_state

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    user_id = update.message.from_user.id

    if is_duplicate(user_id, text):
        return

    if context.user_data.get("ai_mode"):
        if text.lower() in ["exit", "stop", "❌ exit ai", "вийти"]:
            context.user_data["ai_mode"] = False
            await update.message.reply_text("🤖 AI mode stopped. Back to menu.")
            return

        answer = ask_ai(text)
        await update.message.reply_text(f"🤖 {answer}")
        return

    if context.user_data.get("checkout_step") == "name":
        context.user_data["name"] = text
        context.user_data["checkout_step"] = "phone"
        await update.message.reply_text("📞 Enter phone:")
        return

    if context.user_data.get("checkout_step") == "phone":
        context.user_data["phone"] = text
        context.user_data["checkout_step"] = "address"
        await update.message.reply_text("🏠 Enter address:")
        return

    if context.user_data.get("checkout_step") == "address":
        name = context.user_data.get("name")
        phone = context.user_data.get("phone")

        result = create_order(user_id, name, phone, text)

        context.user_data["checkout_step"] = None

        if not result:
            await update.message.reply_text("🛒 Cart is empty")
            return

        order_id, total = result
        await update.message.reply_text(f"✅ Order #{order_id}\n💰 Total: ${total}")
        return

    if context.user_data.get("search_mode"):
        results = search_product(text)

        if not results:
            await update.message.reply_text("❌ Nothing found")
            context.user_data["search_mode"] = False
            return

        for pid, name, price, image, category in results:
            await update.message.reply_text(
                f"🎸 {name}\n📂 {category}\n💰 ${price}",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("➕ Add", callback_data=f"add_{pid}")]
                ])
            )

        context.user_data["search_mode"] = False
        return

    if "products" in text.lower() or "🛍" in text:
        categories = get_categories()

        keyboard = [
            [InlineKeyboardButton(name, callback_data=f"cat_{cid}")]
            for cid, name in categories
        ]

        await update.message.reply_text(
            "📂 Select category:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    if "cart" in text.lower() or "🛒" in text:
        cart = get_cart(user_id)

        if not cart:
            await update.message.reply_text("🛒 Cart is empty")
            return

        total = sum(price for _, _, price in cart)

        msg = "🛒 Your cart:\n\n"
        msg += "\n".join([f"🎸 {name} - 💰 ${price}" for _, name, price in cart])
        msg += f"\n\n💰 Total: ${total}"

        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🧾 Checkout", callback_data="checkout_start")],
            [InlineKeyboardButton("🗑 Clear cart", callback_data="clear_cart")]
        ])

        await update.message.reply_text(msg, reply_markup=keyboard)
        return

    if "search" in text.lower():
        context.user_data["search_mode"] = True
        await update.message.reply_text("🔍 Enter product name:")
        return

    if "ai" in text.lower():
        context.user_data["ai_mode"] = True
        await update.message.reply_text("🤖 Ask me anything")
        return

    reset_user_state(context)
    await update.message.reply_text("📌 Use menu")