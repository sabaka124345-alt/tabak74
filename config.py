import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()]
ORDERS_CHAT_ID = int(os.getenv("ORDERS_CHAT_ID", "0") or 0)

DB_URL = "sqlite+aiosqlite:///shop.db"
CURRENCY = "₽"
SHOP_NAME = "Tabak_74"

ABOUT_TEXT = (
    "ℹ️ <b>Tabak_74</b>\n\n"
    "Мы продаём качественную продукцию в розницу и оптом.\n"
    "Работаем с 18 лет. Быстрая обработка заказов."
)

CONTACTS_TEXT = (
    "📞 <b>Контакты</b>\n\n"
    "Менеджер: @username\n"
    "Телефон: +7 900 000-00-00\n"
    "Время работы: 10:00–22:00"
)

WHOLESALE_TEXT = (
    "🏢 <b>Опт</b>\n\n"
    "Оптовые цены действуют автоматически, когда вы берёте товара "
    "не меньше указанного в карточке количества.\n\n"
    "Хотите постоянные оптовые цены? Отправьте заявку, и менеджер свяжется с вами."
)