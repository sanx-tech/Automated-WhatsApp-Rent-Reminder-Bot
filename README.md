🏠 WhatsApp Rent Reminder Bot

This project is an automated WhatsApp reminder bot built using Python.
It sends a scheduled rent reminder message along with a QR code image using pywhatkit and schedule libraries.

🚀 Features

🔔 Automatically checks daily and sends reminder on the selected date

🖼 Sends a QR image (UPI QR / payment QR)

📆 Customizable reminder date & time

📱 Uses WhatsApp Web automation (no API required)

⚠ No sensitive data stored in code (safe for GitHub)

📂 Project Structure
📁 WhatsApp-Rent-Reminder/
 ┣ 📄 main.py               # Main script
 ┣ 📄 rent_qr.jpg           # (Add your own QR image)
 ┣ 📄 README.md             # Documentation
 ┗ 📄 .gitignore            # Prevent pushing sensitive files

🔧 Installation & Setup
1️⃣ Install dependencies
pip install pywhatkit schedule

2️⃣ Edit configuration in main.py

Set your WhatsApp number:

RECIPIENT_NUMBER = "+91XXXXXXXXXX"


Set reminder date:

REMINDER_DAY = 14


Set reminder time (24-hour format):

REMINDER_TIME = "17:22"

3️⃣ Add your QR image

Place your own file named:

rent_qr.jpg

▶️ Running the Script
python main.py


Keep the script running — it checks automatically every day.

WhatsApp Web will open when sending the message.

🛡 Security Notes

Never upload your real phone number to GitHub

Do not upload your real UPI QR — use a placeholder

.gitignore is included to avoid leaks

📌 Requirements

Python 3.7+

WhatsApp Web logged in (in your default browser)

Stable internet connection

📜 License

This project is open-source and free to use...
