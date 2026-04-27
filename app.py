from flask import Flask, make_response, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return make_response(jsonify(message="Welcome to the Inventory System API"), 200)

if __name__ == '__main__':
    app.run(debug=True)