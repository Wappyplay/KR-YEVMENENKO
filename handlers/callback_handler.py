from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from database.queries import (
    get_products_by_category,
    add_to_cart,
    clear_cart
)

import time

_last_callback = {}

def is_double(user_id, data):
    key = (user_id, data)
    now = time.time()

    if key in _last_callback:
        if now - _last_callback[key] < 1.5:
            return True

    _last_callback[key] = now
    return False

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data
    user_id = query.from_user.id

    if is_double(user_id, data):
        return

    if data.startswith("cat_"):
        category_id = int(data.split("_")[1])
        context.user_data["category_id"] = category_id

        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("💰 Cheap", callback_data="sort_asc"),
                InlineKeyboardButton("💎 Expensive", callback_data="sort_desc")
            ]
        ])

        await query.edit_message_text(
            "📊 Select sort option:",
            reply_markup=keyboard
        )

    elif data.startswith("sort_"):
        category_id = context.user_data.get("category_id")

        if not category_id:
            await query.edit_message_text("❌ Category not selected")
            return

        sort = "asc" if "asc" in data else "desc"

        products = get_products_by_category(category_id, sort)

        if not products:
            await query.edit_message_text("❌ No products found")
            return

        await query.edit_message_text("🎸 Products:")

        for pid, name, price, image in products:
            await query.message.reply_text(
                f"🎸 {name}\n💰 ${price}",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("➕ Add to cart", callback_data=f"add_{pid}")]
                ])
            )

    elif data.startswith("add_"):
        product_id = int(data.split("_")[1])
        add_to_cart(user_id, product_id)

        await query.message.reply_text("✅ Added to cart")

    elif data == "clear_cart":
        clear_cart(user_id)
        await query.edit_message_text("🗑 Cart cleared")

    elif data == "checkout_start":
        context.user_data["checkout_step"] = "name"
        await query.message.reply_text("👤 Enter name:")

    else:
        await query.edit_message_text("❓ Unknown action")