# WhatsApp Message Automation with Python + Selenium

This project automates sending **personalized WhatsApp messages** using **Python, Selenium, and Chrome WebDriver**.  
It reads contacts from a CSV file and sends messages automatically via [WhatsApp Web](https://web.whatsapp.com).

---

## ⚡ Features
- Keeps your WhatsApp Web login session
- Reads contact names and numbers from `contacts.csv`
- Sends **custom messages** automatically
- Skips contacts if an error occurs
- Works with **Google Chrome**

---

## 📦 Requirements
Make sure you have the following installed:

- Python 3.8+
- Google Chrome
- [ChromeDriver](https://sites.google.com/chromium.org/driver/) (auto-installed with `webdriver-manager`)

### Install dependencies
```bash
pip install selenium webdriver-manager
````

---

## 📂 Project Structure

```
├── contacts.csv         # List of contacts (name, number)
├── main.py     # Main script
└── README.md            # Documentation
```

---

## 📝 CSV Format

Your `contacts.csv` must have the following headers:

```csv
name,number
Alice,+911234567890
Bob,+919876543210
```

---

## ▶️ Usage

1. Clone this repository:

   ```bash
   git clone https://github.com/your-username/whatsapp-automation.git
   cd whatsapp-automation
   ```

2. Run the script:

   ```bash
   python send_whatsapp.py
   ```

3. A **Chrome window** will open → **Scan the QR code** with WhatsApp on your phone.

4. Messages will be sent automatically ✅

---

## 💬 Custom Message

In `send_whatsapp.py`, update this section:

```python
# Build personalized message
message = f"""Hi {name}, 
Thanks for signing up for XYZ
"""
```

You can use `f"""Hi {name} ..."""` to **personalize** messages.

---

## ⚠️ Notes

* Use responsibly — **WhatsApp may block accounts** for spammy behavior.
* Add **delays between messages** to reduce risk.
* Works only with **active WhatsApp Web sessions**.

---

## ✅ Example Output

```
👉 Scan the QR code in Chrome, then press Enter here...
✅ Loaded 50 contacts from CSV.
📩 Sent to Alice (+911234567890)
📩 Sent to Bob (+919876543210)
✅ All messages sent!
```

---

## 📜 License

MIT License.
Use at your own risk 🚀

