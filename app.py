from flask import Flask
from flask_cors import CORS
from database import get_connection

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend Running Successfully!"

@app.route("/test-db")
def test_db():
    try:
        conn = get_connection()
        conn.close()
        return "Database Connected Successfully!"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)