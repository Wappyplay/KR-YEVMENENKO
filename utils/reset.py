def reset_user_state(context):
    """
    повний reset станів користувача
    """
    context.user_data["search_mode"] = False
    context.user_data["ai_mode"] = False
    context.user_data["checkout_step"] = None