from flask import Flask
import os

app = Flask(__name__)
VERSION = os.environ.get("APP_VERSION", "dev")

@app.route("/")
def home():
    return f"Hello from the CI/CD demo app! Version: {VERSION}"

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
