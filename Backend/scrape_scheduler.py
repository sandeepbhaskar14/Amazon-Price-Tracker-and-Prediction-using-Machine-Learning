# scrape_scheduler.py

from main import sqlite3, scrape_amazon_product
import datetime
# from email_alert import send_email  # Optional if using email alerts

def check_prices():
    with sqlite3.connect("product_database.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, url, current_price FROM products")
        products = cursor.fetchall()

        if products:
            for product in products:
                product_id, url, old_price = product
                print(f"Checking: {url}")
                
                result = scrape_amazon_product(url)
                new_price = result[2]
                title = result[1]

                if new_price is None:
                    print(f"❌ Could not fetch price for {title}")
                    continue

                print(f"✅ {title} → Old: ₹{old_price} | New: ₹{new_price}")
                print()

                # Update price in DB
                cursor.execute("""
                    UPDATE products
                    SET current_price = ?, last_checked = ?
                    WHERE id = ?
                """, (new_price, datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), product_id))
                
                # update product prices table
                date = datetime.datetime.now().strftime("%Y-%m-%d")
                
                # Prevent duplicate for same day
                cursor.execute("SELECT 1 FROM product_prices WHERE product_id = ? AND date = ?", (product_id, date))
            
                # if not cursor.fetchone():
                cursor.execute("INSERT INTO product_prices (product_id, date, price) VALUES (?, ?, ?)",(product_id, date, new_price))
                conn.commit()

                # Optional: Trigger alert
                if new_price < old_price:
                    print(f"📢 ALERT: {title} dropped to ₹{new_price} (target was ₹{old_price})")
                    # send_email(title, url, new_price)  # Add email logic if needed
        
        else:
            print('No product in database yet!')
