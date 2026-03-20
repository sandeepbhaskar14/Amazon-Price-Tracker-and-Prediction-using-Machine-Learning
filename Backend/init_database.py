import sqlite3

def init_db():
    conn = sqlite3.connect("product_database.db")
    c = conn.cursor()
    
    # Create users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')
    
    # Create products table
    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            product_name TEXT,
            url TEXT,
            current_price REAL,
            last_checked TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    c.execute('DROP TABLE product_prices')
    # create product prices table to track price every 12 hours
    c.execute('''
        CREATE TABLE IF NOT EXISTS product_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            date TEXT,           -- 'YYYY-MM-DD'
            price REAL,
            FOREIGN KEY(product_id) REFERENCES products(id)
        )  
    ''')
    
    conn.commit()
    conn.close()
