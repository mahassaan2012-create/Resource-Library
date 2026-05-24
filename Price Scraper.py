import requests
from bs4 import BeautifulSoup
import time

# 1. Define target URL and browser headers to avoid being blocked
URL = "https://booksallover.com" # Replace with your target URL
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
TARGET_PRICE = 50.00  # Alert me if price drops below this number

def check_price():
    try:
        # 2. Fetch the webpage content
        response = requests.get(URL, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # 3. Locate the price element (Adjust the tag and class name for your target site)
        # Example: <span class="a-price-whole">49.99</span>
        price_element = soup.find("span", class_="price-tag") 
        
        if not price_element:
            print("❌ Error: Could not find the price element on the page.")
            return

        # 4. Clean the extracted text and convert to a clean decimal number
        price_text = price_element.get_text().strip()
        # Remove currency symbols ($) or commas (,) if present
        clean_price = "".join(c for c in price_text if c.isdigit() or c == '.')
        current_price = float(clean_price)
        
        print(f"💰 Current Price: ${current_price:.2f}")
        
        # 5. Check against target budget
        if current_price <= TARGET_PRICE:
            print("🚨 ALERT: Price dropped! Time to buy!")
            send_notification(current_price)
        else:
            print("⏳ Still too expensive. Checking again later...")
            
    except Exception as e:
        print(f"❌ Scraping failed: {e}")

def send_notification(price):
    # Placeholder function for real-time alerts
    print(f"📧 Notification sent: The item is now down to ${price:.2f}!")

# Example execution loop (Checks every 6 hours)
if __name__ == "__main__":
    print("🚀 Starting the Price Tracker...")
    while True:
        check_price()
        time.sleep(21600)  # 21,600 seconds = 6 hours
