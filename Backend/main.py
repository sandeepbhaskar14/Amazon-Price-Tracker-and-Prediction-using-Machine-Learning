from flask import Flask, request, jsonify, session
from flask_cors import CORS
from scrapper_backend import scrape_amazon_product
import sqlite3
import jwt, time, threading
import datetime
from init_database import init_db

app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_keyd3f8a6a8e24c4c3ea7f9b9c4e7a113cf4eb839927e6a5f761f2ce94804bc9e78"
CORS(app)
    
# initialising the database
init_db()

# global variables
url = ''
user_id = ''
product_title = ''
product_price = ''
specs = {}
product_add = False

# function to add product info into the database
def add_productDB(user_id, url, title, current_price):
    conn = sqlite3.connect('product_database.db')
    cursor = conn.cursor()
    
    cursor.execute(
        '''
            INSERT INTO products (user_id, product_name, url, current_price, last_checked) 
            VALUES ("{}", "{}", "{}", "{}", "{}")
        '''.format(user_id, title, url, current_price, datetime.datetime.utcnow())
    )
    # commit the changes and close the connection
    conn.commit()
    conn.close()
    

# function to search for amazon product and srcape specs, product_title, product_price
@app.route('/search-product', methods=['POST'])
def search_product():    
    global url, product_title, product_price, specs, product_add
    data = request.get_json()
    url = data.get('url')
    
    # conn = sqlite3.connect('product_database.db')
    # c = conn.cursor()
    # c.execute('SELECT * from products WHERE {} = url AND ')
    
    product_info = scrape_amazon_product(url)
    
    if product_info == 503:
        return jsonify({
            'status_code': 503,
            'message': 'Failed to retrieve the page. Status code: 503'
        })
        
    specs, product_title, product_price = product_info
    if product_title == 'No Title Found' and product_price == None:
        product_add = False
    else:
        product_add = True
        
    return jsonify({
        'status_code': 200,
        "message": "success",
        "url": url,
        "title": product_title,
        "current_price": product_price,
        "specifications": specs
    })
    
def verify_token():
    token = None
    print(request.headers)
    if "Authorization" in request.headers and len(request.headers["Authorization"].split()) == 2: # [bearer, token]
        token = request.headers["Authorization"].split()[1]
    if not token:
        return None, jsonify({"message": "Token is missing!"}), 401
    try:
        data = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"])
        user_id = data["user_id"]
        return user_id, None, None
    except:
        return None, jsonify({"message": "Token is invalid!"}), 403
    
    
# function requested by client to add product into database
@app.route('/add-product', methods=['POST'])
def add_product():
    global url, product_title, product_price, specs, product_add
    
    user_id, error_response, status_code = verify_token()
    if status_code == 401:
        return jsonify({
            "status_code": 401,
            "message": "Token is missing!"
        })
    elif status_code == 403:
        return jsonify({
            "status_code": 403,
            "message": "Token is invalid!"
        })
            
    else:
        data = request.json
        
        if product_add:
            add_productDB(user_id, url, product_title, product_price)
            product_add = False
            
            return jsonify({
                "status_code":200,
                "message": "Product added",
                "title": product_title,
                "current_price": product_price,
                "specifications": specs
            })
        else:
            return jsonify({
            "message": "Product didn't added",
            "title": product_title,
            "current_price": product_price
        })

    
# function requested by client to fetch product list
@app.route('/get-products', methods=['GET'])
def get_products():
    user_id, error_response, status_code = verify_token()
    if status_code == 401:
        return jsonify({
            "status_code": 401,
            "message": "Token is missing!"
        })
    elif status_code == 403:
        return jsonify({
            "status_code": 403,
            "message": "Token is invalid!"
        })
    else:
        conn = sqlite3.connect("product_database.db")
        c = conn.cursor()
        c.execute("SELECT id, product_name, url, current_price, last_checked FROM products WHERE user_id = ?", (user_id,))
        rows = c.fetchall()
        # print(rows)
        conn.close()
        return jsonify([{
            "status_code": 200,
            "id": row[0],
            "product_name": row[1],
            "url": row[2],
            "product_price": row[3],
            "last_checked": row[4]
        } for row in rows])


if __name__ == "__main__":
    from login_register import *  # just want to keep login/register methods in another file
    
    def schedular():
        from scrape_scheduler import check_prices
        while True:
            check_prices()
            time.sleep(12 * 60 * 60)  # 12 hours

    thread = threading.Thread(target=schedular, daemon=True)
    thread.start()
    print('Schedular thread is running')
    print('Total threads: {}'.format(threading.active_count()))
    
    app.run(debug=True, use_reloader=False)

