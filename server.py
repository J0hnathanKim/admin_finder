from flask import Flask, abort

app = Flask(__name__)

@app.get("/")
def home():
    return "home", 200

@app.get("/admin")
def admin():
    return "admin page", 200

@app.get("/admin.php")
def admin_php():
    return "admin.php exists but forbidden", 403

@app.get("/login")
def login():
    return "login", 200

@app.get("/secret")
def secret():
    abort(404)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
