from flask import Flask, request, jsonify
from dotenv import load_dotenv
load_dotenv()
import os

from pyngrok import ngrok
from flask_cors import CORS

NGROK_AUTH_TOKEN = os.getenv("NGROK_AUTH_TOKEN")

app = Flask(__name__)
CORS(app)

@app.route('/api/hello', methods=['GET'])
def hello():
    return jsonify({'message': 'Call Me Yathesh!'})


if __name__ == '__main__':
    port = 7000   

    ngrok.set_auth_token(NGROK_AUTH_TOKEN)
    public_url = ngrok.connect(port).public_url
    print(f" * ngrok tunnel \"{public_url}\" -> \"http://localhost:{port}\"")
    app.run(port=port)