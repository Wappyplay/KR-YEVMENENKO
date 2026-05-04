from database.db import get_connection


def create_user(user_id, name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT IGNORE INTO users (telegram_id, name) VALUES (%s, %s)",
        (user_id, name)
    )

    conn.commit()
    cursor.close()
    conn.close()


def get_categories():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name FROM categories")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


def get_products_by_category(category_id, sort=None):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT id, name, price, image_url
        FROM products
        WHERE category_id = %s
    """

    if sort == "asc":
        query += " ORDER BY price ASC"
    elif sort == "desc":
        query += " ORDER BY price DESC"

    cursor.execute(query, (category_id,))
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


def search_product(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.id, p.name, p.price, p.image_url, c.name
        FROM products p
        JOIN categories c ON p.category_id = c.id
        WHERE p.name LIKE %s
    """, (f"%{name}%",))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


def add_to_cart(user_id, product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO cart (user_id, product_id) VALUES (%s, %s)",
        (user_id, product_id)
    )

    conn.commit()
    cursor.close()
    conn.close()


def get_cart(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.id, p.name, p.price
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = %s
    """, (user_id,))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


def clear_cart(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM cart WHERE user_id = %s", (user_id,))
    conn.commit()

    cursor.close()
    conn.close()


def create_order(user_id, name, phone, address):
    conn = get_connection()
    cursor = conn.cursor()

    cart_items = get_cart(user_id)

    if not cart_items:
        return None

    total = sum(price for _, _, price in cart_items)

    cursor.execute("""
        INSERT INTO orders (user_id, total_price, status, customer_name, phone, address)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (user_id, total, "NEW", name, phone, address))

    order_id = cursor.lastrowid

    for product_id, _, _ in cart_items:
        cursor.execute("""
            INSERT INTO order_items (order_id, product_id)
            VALUES (%s, %s)
        """, (order_id, product_id))

    conn.commit()
    clear_cart(user_id)

    cursor.close()
    conn.close()

    return order_id, total