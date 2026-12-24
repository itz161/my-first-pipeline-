from flask import Flask, render_template

app = app = Flask(__name__, template_folder="tempelates")

def add(a, b):
    return a + b

def greet(name):
    return f"Hello, {name}! Pipeline chal rahi hai."

@app.route("/")
def home():
    return render_template("index.html", message=greet("Keshav"), result=add(2, 3))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
