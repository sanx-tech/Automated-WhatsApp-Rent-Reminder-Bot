import pywhatkit
import schedule
import time
import datetime

# Function to send WhatsApp reminder
def send_whatsapp_reminder():
    print("⏰ Running reminder check at:", datetime.datetime.now())
    
    # Check if today is 1st of the month
    today = datetime.datetime.now()
    if today.day == 14:
        try:
            # Send the QR scanner image with message
            pywhatkit.sendwhats_image(
                "+91",                 # 🔁 Replace with tenant's number
                "rent_qr.jpg",                   # 📷 QR scanner image file
                "🏠 Monthly Rent ₹8000 is due. Please scan and pay. Thank you!",
                wait_time=20                     # ⏳ Wait before sending (to load WhatsApp Web)
            )
            print("✅ WhatsApp reminder sent successfully.")
        except Exception as e:
            print("❌ Failed to send WhatsApp reminder:", e)
    else:
        print("📅 Today is not the 1st. No reminder sent.")

# Schedule to check daily at 10:00 AM
schedule.every().day.at("17:22").do(send_whatsapp_reminder)

# Loop to keep the scheduler running
while True:
    schedule.run_pending()
    time.sleep(60)
