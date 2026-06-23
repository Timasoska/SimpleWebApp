import os
from flask import Flask

app = Flask(__name__)

MESSAGE = os.getenv("APP_MESSAGE", "Hello from my app!")
PORT = int(os.getenv("APP_PORT", "8000"))

@app.route("/")
def index():
	return f"<h1>{MESSAGE}</h1>"

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=PORT)
