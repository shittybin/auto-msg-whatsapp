import time
import csv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import urllib.parse

# --- Setup Chrome ---
chrome_options = Options()
chrome_options.add_argument("--user-data-dir=./User_Data")  # Keep login session
chrome_options.add_argument("--profile-directory=Default")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)
wait = WebDriverWait(driver, 30)

# --- Open WhatsApp Web ---
driver.get("https://web.whatsapp.com")
input("👉 Scan the QR code in Chrome, then press Enter here...")

# --- Load contacts from CSV ---
contacts = []
with open("contacts.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        contacts.append(row)

print(f"✅ Loaded {len(contacts)} contacts from CSV.")

# --- Send personalized messages ---
for contact in contacts:
    number = contact["number"].replace("+", "")
    name = contact["name"]

    # Build personalized message
    message = f"""Your Message Here"""
    
    # Encode message for URL
    encoded_message = urllib.parse.quote(message)

    try:
        # Open chat URL with pre-filled message
        driver.get(f"https://web.whatsapp.com/send?phone={number}&text={encoded_message}")
        time.sleep(8)  # Wait for chat to load

        # Press Enter to send message
        message_box = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true' and @data-tab='10']"))
        )
        message_box.send_keys("\n")  # Enter sends the message

        print(f"📩 Sent to {name} ({number})")
        time.sleep(5)  # Delay between messages

    except Exception as e:
        print(f"❌ Could not send to {name} ({number}): {e}")

driver.quit()
print("✅ All messages sent!")
