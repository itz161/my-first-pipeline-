from flask import Flask

app = Flask(__name__)

def add(a, b):
    return a + b

def greet(name):
    return f"Hello, {name}! Pipeline chal rahi hai."

@app.route("/")
def home():
    return f"<h1>{greet('Keshav')}</h1><p>2 + 3 = {add(2, 3)}</p><p>Status: Live on Production Server!</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
