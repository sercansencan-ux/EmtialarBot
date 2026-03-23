import yfinance as yf
import telebot
import time
# --- AYARLAR ---
TOKEN = '8734084515:AAGNMucY_4S6miQo34SqJdze0TuJhSGVK7o'
CHAT_ID = '8181200789'
bot = telebot.TeleBot(TOKEN)
def analiz_et():
    # Altın verisini çekiyoruz
    data = yf.download("GC=F", period="1d", interval="15m")
    current_price = data['Close'].iloc[-1]
    
    # Mesaj gönderimi
    msg = f"✅ Sistem Aktif!\n🟡 Altın Ons Fiyatı: {current_price:.2f}$"
    bot.send_message(CHAT_ID, msg)
    print("Mesaj gönderildi.")

while True:
    try:
        analiz_et()
        time.sleep(3600) # Her 1 saatte bir rapor verir
    except Exception as e:
        print(f"Hata: {e}")
        time.sleep(60)
