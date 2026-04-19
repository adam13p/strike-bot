import telebot
import time

# 1. إعداد البوت
TOKEN = '8646177271:AAEtcDtUh1qoiqa-7Ehaq8ytXoQSF62ce_0'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: message.text and message.text.startswith('/sh'))
def handle_strike(message):
    try:
        # تقسيم الرسالة: نأخذ كل شيء بعد أول مسافة
        # إذا كتبت "/sh مصطفى"، سيأخذ "مصطفى"
        parts = message.text.split(' ', 1)
        
        if len(parts) > 1:
            input_text = parts[1]
            formatted_text = f"<s><i>{input_text}</i></s>"
            bot.reply_to(message, formatted_text, parse_mode="HTML")
        else:
            # إذا أرسل /sh فقط بدون كلام، وأراد شطب رسالة سابقة (Reply)
            if message.reply_to_message and message.reply_to_message.text:
                input_text = message.reply_to_message.text
                formatted_text = f"<s><i>{input_text}</i></s>"
                bot.reply_to(message, formatted_text, parse_mode="HTML")
            else:
                bot.reply_to(message, "يرجى كتابة نص بعد الأمر، مثال: /sh مصطفى")
                
    except Exception as e:
        print(f"Error: {e}")

# تنظيف العمليات السابقة
bot.remove_webhook()
time.sleep(1)

print("تم تصحيح البوت! جربه الآن: /sh وبعده كلام")
bot.infinity_polling()
