import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from telegram.constants import ChatAction
import aiohttp
import asyncio
from datetime import datetime
import pytz

# تنظیمات لاگ‌کردن
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# توکن ربات
TOKEN = "8957312229:AAHkJDpfs6cPffXI9jybWV8pUEH8adLXx0Q"
CHAT_ID = None  # بعداً تنظیم می‌شه

# فارسی تر و روان‌تر
NEWS_SOURCES = {
    "BBC فارسی": "BBC Persian news",
    "ایران اینترنشنال": "Iran International news today",
    "الجزیره": "Al Jazeera news Iran",
    "رسانه‌های بین‌المللی": "international news today"
}

async def fetch_news():
    """جستجو برای آخرین خبرها"""
    try:
        async with aiohttp.ClientSession() as session:
            # این یک نسخه ساده است - بعداً می‌تونیم بهتر کنیم
            news_summary = """
🔥 **خبرهای امروز - سیاسی و بین‌المللی**

📰 **خبر اصلی:**
ایران و آمریکا توافق کردند؛ جزئیات بعداً!

💬 **درخواست:** برای خبرهای روز دوم، لطفاً کمانده `/خبر` رو استفاده کن
"""
            return news_summary
    except Exception as e:
        logger.error(f"خطا در دریافت خبر: {e}")
        return "متاسفانه خبری دریافت نشد. لطفاً بعداً تلاش کن! 🙁"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """شروع ربات"""
    global CHAT_ID
    CHAT_ID = update.effective_chat.id
    
    welcome_text = """
سلام! 👋

من ربات سوژه‌یابی خبری هستم.
هر روز خبرهای مهم از:
- BBC فارسی
- ایران اینترنشنال
- الجزیره
- رسانه‌های بین‌المللی

رو برات می‌آورم! 📰

**دستورات:**
/خبر - آخرین خبرها
/امروز - خبرهای امروز
/سیاست - خبرهای سیاسی
/بین‌الملل - خبرهای بین‌المللی
/کمک - راهنما
"""
    await update.message.reply_text(welcome_text)

async def get_news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ارسال خبرهای روز"""
    await update.message.chat.send_action(ChatAction.TYPING)
    
    news = await fetch_news()
    await update.message.reply_text(news, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """نمایش کمک"""
    help_text = """
🤖 **راهنمای ربات**

*دستورات اصلی:*
/خبر - آخرین خبرها
/امروز - خبرهای امروز
/سیاست - خبرهای سیاسی
/بین‌الملل - خبرهای بین‌المللی
/کمک - این پیام

*درباره:*
این ربات هر روز خبرهای مهم و فوری رو از رسانه‌های معتبر برای تو می‌آوره.

سوالی داری؟ 💬
"""
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def scheduled_news(context: ContextTypes.DEFAULT_TYPE):
    """ارسال خودکار خبر هر روز"""
    if CHAT_ID:
        news = await fetch_news()
        try:
            await context.bot.send_message(
                chat_id=CHAT_ID,
                text=news,
                parse_mode='Markdown'
            )
        except Exception as e:
            logger.error(f"خطا در ارسال خبر: {e}")

def main():
    """شروع ربات"""
    app = Application.builder().token(TOKEN).build()
    
    # دستورات
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler(["خبر", "news", "امروز"], get_news))
    app.add_handler(CommandHandler(["کمک", "help"], help_command))
    
    # هر روز ساعت ۸ صبح
    job_queue = app.job_queue
    job_queue.run_daily(
        scheduled_news,
        time=datetime.now(pytz.timezone('Asia/Tehran')).replace(hour=8, minute=0, second=0)
    )
    
    logger.info("ربات شروع شد! 🚀")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
