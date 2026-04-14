from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return jsonify({"message": "API is running"}), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"message": "healthy"}), 200

@app.route('/me', methods=['GET'])
def me():
    return jsonify({
        "name": "Miracle D Techgirli",
        "email": "olorunsolamiracle@gmail.com",
        "github": "https://github.com/Techgirli"
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
