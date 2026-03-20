#web app
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/receive-data', methods=['POST'])
def receive_data():
    data = request.get_json()
    print('Received data', data)
    return jsonify({'Message':"Data received", 'data': data}), 200

app.run(port = 5000, debug=True)