from main import *


# Register route
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    conn = sqlite3.connect("product_database.db")
    c = conn.cursor()
    
    try:
        c.execute('''
                INSERT INTO users(username, password) VALUES ('{}', '{}')
                '''.format(data['username'], data['password']))
        conn.commit()
        return jsonify({"message": "User registered!", "status_code": 200})
    except sqlite3.IntegrityError:
        return jsonify({"message": "Username already exists!", "status_code": 400})
    finally:
        conn.close()
        
# Login route
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    conn = sqlite3.connect("product_database.db")
    c = conn.cursor()
    c.execute("SELECT id, password FROM users WHERE username = ?", (data["username"],))
    result = c.fetchone()
    conn.close()

    if result and result[1] == data["password"]:
        token = jwt.encode({
            "user_id": result[0],
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=12)
        }, app.config["SECRET_KEY"], algorithm="HS256")
        return jsonify({"token": token})
    return jsonify({"message": "Invalid credentials"}), 401
        
